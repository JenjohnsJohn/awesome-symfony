def action(segment):
    if segment == "new":
        return "create"
    if segment.isascii() and segment.isdigit():
        return "show"
    return "missing"


if __name__ == "__main__":
    assert action("new") == "create"
    assert action("42") == "show"
    assert action("-1") == "missing"
    print("All examples passed")
