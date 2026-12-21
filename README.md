# Awesome Symfony

Separate a static route from a numeric article ID.

## Decision

Compare an unrestricted /articles/{id} with a digits-only route requirement. Keeping the parameter narrow allows /articles/new to select the creation form independently of declaration order. Test each path and check which controller ran.

## Reading path

1. [Set route requirements](https://symfony.com/doc/current/routing.html)
2. [Pass route values to controllers](https://symfony.com/doc/current/controller.html)
3. [Check responses in functional tests](https://symfony.com/doc/current/testing.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def action(segment):
    if segment == "new":
        return "create"
    if segment.isascii() and segment.isdigit():
        return "show"
    return "missing"

assert action("new") == "create"
assert action("42") == "show"
assert action("-1") == "missing"
```

## Limitations

The model matches one decoded segment only. Methods, host, localization and trailing slashes are outside the example. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
