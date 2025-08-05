## Quickstart
- [ ] Make sure to menton to have uv installed
- [ ] [!TIP] markdown not rendered properly
- [ ] `uv init` should be the in the list of commands to do
- [ ] Typo issues in second code snippet (App page decorator) `return air.H1(...)` instead of `return H1(...)`
- [ ] Cheeseform bug, even after adding `form_data` argument
```
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/protocols/http/httptools_impl.py", line 409, in run_asgi
    result = await app(  # type: ignore[func-returns-value]
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/middleware/proxy_headers.py", line 60, in __call__
    return await self.app(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/applications.py", line 1054, in __call__
    await super().__call__(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/applications.py", line 113, in __call__
    await self.middleware_stack(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/middleware/errors.py", line 186, in __call__
    raise exc
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/middleware/errors.py", line 164, in __call__
    await self.app(scope, receive, _send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/middleware/exceptions.py", line 63, in __call__
    await wrap_app_handling_exceptions(self.app, conn)(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/_exception_handler.py", line 53, in wrapped_app
    raise exc
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/_exception_handler.py", line 42, in wrapped_app
    await app(scope, receive, sender)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/routing.py", line 716, in __call__
    await self.middleware_stack(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/routing.py", line 736, in app
    await route.handle(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/routing.py", line 290, in handle
    await self.app(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/routing.py", line 78, in app
    await wrap_app_handling_exceptions(app, request)(scope, receive, send)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/_exception_handler.py", line 53, in wrapped_app
    raise exc
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/_exception_handler.py", line 42, in wrapped_app
    await app(scope, receive, sender)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/starlette/routing.py", line 75, in app
    response = await f(request)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/routing.py", line 302, in app
    raw_response = await run_endpoint_function(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/routing.py", line 213, in run_endpoint_function
    return await dependant.call(**values)
  File "/home/pigwin/air/helloair/main.py", line 35, in cheese_info
    cheese = await CheeseForm.validate(form_data=request)
TypeError: AirForm.validate() missing 1 required positional argument: 'self'
```
- [ ] Cheeseform bug using Depedency Inejection
```
Traceback (most recent call last):
  File "/usr/lib/python3.10/multiprocessing/process.py", line 314, in _bootstrap
    self.run()
  File "/usr/lib/python3.10/multiprocessing/process.py", line 108, in run
    self._target(*self._args, **self._kwargs)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/_subprocess.py", line 80, in subprocess_started
    target(sockets=sockets)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/server.py", line 67, in run
    return asyncio.run(self.serve(sockets=sockets))
  File "/usr/lib/python3.10/asyncio/runners.py", line 44, in run
    return loop.run_until_complete(main)
  File "uvloop/loop.pyx", line 1518, in uvloop.loop.Loop.run_until_complete
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/server.py", line 71, in serve
    await self._serve(sockets)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/server.py", line 78, in _serve
    config.load()
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/config.py", line 436, in load
    self.loaded_app = import_from_string(self.app)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/uvicorn/importer.py", line 19, in import_from_string
    module = importlib.import_module(module_str)
  File "/usr/lib/python3.10/importlib/__init__.py", line 126, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
  File "<frozen importlib._bootstrap>", line 1050, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1027, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1006, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 688, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 883, in exec_module
  File "<frozen importlib._bootstrap>", line 241, in _call_with_frames_removed
  File "/home/pigwin/air/helloair/main.py", line 34, in <module>
    async def cheese_info(cheese: Annotated[CheeseForm, Depends(CheeseForm.validate)]):
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/routing.py", line 995, in decorator
    self.add_api_route(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/routing.py", line 934, in add_api_route
    route = route_class(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/routing.py", line 555, in __init__
    self.dependant = get_dependant(path=self.path_format, call=self.endpoint)
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/dependencies/utils.py", line 292, in get_dependant
    sub_dependant = get_param_sub_dependant(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/dependencies/utils.py", line 126, in get_param_sub_dependant
    return get_sub_dependant(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/dependencies/utils.py", line 162, in get_sub_dependant
    sub_dependant = get_dependant(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/dependencies/utils.py", line 285, in get_dependant
    param_details = analyze_param(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/dependencies/utils.py", line 488, in analyze_param
    field = create_model_field(
  File "/home/pigwin/air/helloair/.venv/lib/python3.10/site-packages/fastapi/utils.py", line 98, in create_model_field
    raise fastapi.exceptions.FastAPIError(
fastapi.exceptions.FastAPIError: Invalid args for response field! Hint: check that dict[typing.Any, typing.Any] | starlette.datastructures.FormData is a valid Pydantic field type. If you are using a return type annotation that is not a valid Pydantic field (e.g. Union[Response, dict, None]) you can disable generating the response model from the type annotation with the path operation decorator parameter response_model=None. Read more: https://fastapi.tiangolo.com/tutorial/response-model/
```

## Tutorial
- [ ] Mention the need to create a `templates` folder because newbies will not know that
- [ ] Under Jinja example, update import of FastAPI to add Request