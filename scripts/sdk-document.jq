# Writes the document openapi-python-client generates the SDK from, out of openapi.json, the API's
# document. Each step sets aside what XipDrive, the SDK's client, sends itself, or what the generated
# code would read more narrowly than the API answers, and refuses a document whose shape the step
# doesn't know, so that a change there is looked at before the SDK is generated from it.

def operations(f): .paths |= map_values(map_values(if type == "object" then f else . end));

# The references into the document's components a value holds, and each that those lead to.
def pointed: [.. | objects | ."$ref"? | strings | select(startswith("#/components/"))];
def followed($document):
  {seen: [], todo: .}
  | until(.todo == [];
      .todo[0] as $ref
      | .todo |= .[1:]
      | if (.seen | index($ref)) != null then .
        else .seen += [$ref] | .todo += ($document | getpath($ref | ltrimstr("#/") | split("/")) | pointed) end)
  | .seen;

# The names of the schemas a value's references lead to, by one step.
def refs: [.. | objects | ."$ref"? | strings | select(startswith("#/components/schemas/")) | ltrimstr("#/components/schemas/")];

# Each schema a list of schema names leads to by references, the names themselves among them.
def reachable($schemas):
  {seen: [], todo: .}
  | until(.todo == [];
      .todo[0] as $name
      | .todo |= .[1:]
      | if (.seen | index($name)) != null then .
        else .seen += [$name] | .todo += ($schemas[$name] | refs) end)
  | .seen;

# The SDK offers what a team's API key is for, but the IPFS Pinning Service API at /pins, which
# IPFS's own tools call: the /my operations take a person's access token and the /.well-known one is
# an OAuth library's to read. scripts/sdk-operations.json names each operation offered and each set
# aside, by its method and path, and a document with one it doesn't name, or without one it offers,
# is looked at before the SDK is generated from it. The ones set aside go, with the parts of the
# document only they use and the access token's scheme.
$operations[0] as $list
| [.paths | to_entries[] | .key as $path | .value | keys[]
   | select(. as $method | ["get", "put", "post", "delete", "options", "head", "patch", "trace"] | index($method) != null)
   | "\(.) \($path)"] as $named
| if ($named - $list.offered - $list.aside) != [] or ($list.offered - $named) != [] then
    error("openapi.json's operations aren't those scripts/sdk-operations.json names: \((($named - $list.offered - $list.aside) + ($list.offered - $named)) | join(", ")): say which the SDK offers before generating it")
  else . end
| . as $whole
| .paths |= with_entries(.key as $path | .value |= with_entries(select("\(.key) \($path)" as $operation | $list.aside | index($operation) == null)))
| (([.paths, .webhooks] | pointed | followed($whole))) as $used
| (($whole.paths | pointed | followed($whole)) - $used) as $unused
| delpaths($unused | map(ltrimstr("#/") | split("/")))
| .paths |= with_entries(select(.value != {}))
| del(.components.securitySchemes.oauth2)

# The SDK takes an API key alone, and XipDrive sends it on every request. The document's security,
# which names that key's scheme, is set aside, so every call takes the client alike.
| if (.components.securitySchemes | keys) != ["apiKey"]
  or .components.securitySchemes.apiKey.type != "http"
  or .components.securitySchemes.apiKey.scheme != "bearer"
then error("openapi.json's security schemes aren't apiKey, a bearer token, alone: see what the SDK should offer before generating it")
else . end
| del(.components.securitySchemes, .security)
| operations(del(.security))

# XipDrive names API_VERSION in Xip-Version on every request, so no call takes a version of its own.
| .info.version as $version
| if (.components.parameters.XipVersion | .name != "Xip-Version" or .in != "header" or (.required // false) or .schema.enum != [$version]) then
    error("openapi.json's Xip-Version isn't an optional header taking \($version) alone: see how the SDK should offer a choice of versions before generating it")
  else . end
| operations(if has("parameters") then .parameters |= map(select(. != {"$ref": "#/components/parameters/XipVersion"})) else . end)
| del(.components.parameters.XipVersion)
| if [.. | objects | select(.name? == "Xip-Version" or ."$ref"? == "#/components/parameters/XipVersion")] != [] then
    error("openapi.json names Xip-Version somewhere other than its parameter XipVersion: see how the SDK should send it before generating it")
  else . end

# The audit trail answers JSON lines, which the generator reads no further than text: GET /audit/events
# is set aside as the text it answers, its lines, and AuditLine, the one schema only that answer used,
# goes with it. The step refuses a document with another answer that isn't JSON, and a schema that
# names AuditLine other than that answer, so that a change there is looked at before the SDK is generated
# from it.
| [.paths[][] | objects | select(has("responses")) | .responses[] | select(has("content")) | .content | keys[] | select(. != "application/json")] as $other
| if $other != ["application/x-ndjson"] then
    error("openapi.json answers a media type other than JSON, or other than the audit trail's JSON lines: see how the SDK should read it before generating it")
  else . end
| if [.paths[][] | objects | select(has("responses")) | .responses[] | select(has("content")) | select(.content | has("application/x-ndjson")) | .content["application/x-ndjson"].schema."$ref"] != ["#/components/schemas/AuditLine"] then
    error("openapi.json's JSON lines aren't the audit trail's AuditLine: see how the SDK should read them before generating it")
  else . end
| .paths |= map_values(map_values(if type == "object" and has("responses") then
    .responses |= map_values(if has("content") and (.content | has("application/x-ndjson")) then .content = {"text/plain": {"schema": {"type": "string"}}} else . end)
  else . end))
| if [.. | objects | ."$ref"? | strings | select(. == "#/components/schemas/AuditLine")] != [] then
    error("openapi.json names AuditLine beyond the audit trail's JSON lines: see how the SDK should read it before generating it")
  else . end
| del(.components.schemas.AuditLine)

# An answer's set of values may gain one within its version, which the SDK reads rather than refuses,
# as the document's Additions rule asks: each enum under the schemas is set aside, and its value is
# read as the string it is, the schema's description still naming the values the version gives. The
# schemas only answers use are the ones set aside: so the step refuses a request body that isn't
# JSON by a reference to one of the schemas, a schema a request body names, or leads to by references,
# that holds an enum, and an enum on anything but a string. A request's parameters keep theirs.
| . as $document
| [.paths[][] | objects | select(has("requestBody")) | .requestBody] as $bodies
| if [$bodies[] | select(
      (.content | type) != "object"
      or (.content | keys) != ["application/json"]
      or (.content["application/json"].schema | type) != "object"
      or (.content["application/json"].schema | keys) != ["$ref"]
      or (.content["application/json"].schema."$ref" | type) != "string"
      or (.content["application/json"].schema."$ref" | startswith("#/components/schemas/") | not)
      or ($document.components.schemas[.content["application/json"].schema."$ref" | ltrimstr("#/components/schemas/")] | type) != "object"
    )] != [] then
    error("a request body in openapi.json isn't JSON by a reference to one of its schemas: see how the SDK should read its values before generating it")
  else . end
| if [$bodies[] | [.content["application/json"].schema."$ref" | ltrimstr("#/components/schemas/")] | reachable($document.components.schemas)[] | select(($document.components.schemas[.] | type) != "object")] != [] then
    error("a schema a request body leads to by references isn't in openapi.json's schemas: see how the SDK should read its values before generating it")
  else . end
| if [$bodies[] | [.content["application/json"].schema."$ref" | ltrimstr("#/components/schemas/")] | reachable($document.components.schemas)[] | $document.components.schemas[.] | .. | objects | select(.enum? | type == "array")] != [] then
    error("a schema a request body names, or leads to by references, holds an enum: see how the SDK should read an answer's values apart from a request's before generating it")
  else . end
# A date-time the API takes in a query is the API's own text, such as 2026-11-02T14:05:09.123Z, with its
# milliseconds and its Z, which the datetime the generator would take writes otherwise, as
# 2026-11-02T14:05:09+00:00: each query parameter's date-time is set aside, so that the call takes the
# text. The step refuses a request body that leads to a date-time, which it doesn't set aside.
| if [$bodies[] | [.content["application/json"].schema."$ref" | ltrimstr("#/components/schemas/")] | reachable($document.components.schemas)[] | $document.components.schemas[.] | .. | objects | select(.format? == "date-time")] != [] then
    error("a schema a request body names, or leads to by references, holds a date-time: see how the SDK should write it before generating it")
  else . end
| operations(if has("parameters") then .parameters |= map(if .in? == "query" and .schema.format? == "date-time" then del(.schema.format) else . end) else . end)
| if [.components.schemas | .. | objects | select(.enum? | type == "array") | select(.type != "string")] != [] then
    error("an enum under openapi.json's schemas isn't on a string: see how the SDK should read it before generating it")
  else . end
| .components.schemas |= walk(if type == "object" and (.enum? | type == "array") then del(.enum) else . end)
