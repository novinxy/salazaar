# JS `switch` to Python `match` Conversion Tests

This file contains examples and tests for converting JavaScript `switch` statements to Python 3.10+ `match` statements.

---

## Test case: simple value matching

JavaScript:
```js
switch (value) {
    case 1:
        result = "one";
        break;
    case 2:
        result = "two";
        break;
    default:
        result = "other";
}
```

Python:
```py
match value:
    case 1:
        result = 'one'
    case 2:
        result = 'two'
    case _:
        result = 'other'
```


## Test case: multiple cases - fallthrough

JavaScript:
```js
switch (color) {
    case "red":
    case "blue":
        flag = true
    case "yellow":
        result = "primary";
    case "green":
        sayHello();
        break;
    case "black":
        flag = false
    case "white":
        sayHello();
        break;
    default:
        result = "unknown";
}
```

Python:
```py
match color:
    case 'red':
        flag = True
        result = 'primary'
        sayHello()
    case 'blue':
        flag = True
        result = 'primary'
        sayHello()
    case 'yellow':
        result = 'primary'
        sayHello()
    case 'green':
        sayHello()
    case 'black':
        flag = False
        sayHello()
    case 'white':
        sayHello()
    case _:
        result = 'unknown'
```


## Test case: multiple cases - no fallthrough on return

JavaScript:
```js
function hello() {
    switch (color) {
        case "red":
        case "blue":
            return true
        case "yellow":
            return false
    }
}
```

Python:
```py
def hello():
    match color:
        case 'red':
            return True
        case 'blue':
            return True
        case 'yellow':
            return False
```


## Test case: switch with expressions

JavaScript:
```js
switch (x + y) {
    case 10:
        result = "ten";
        break;
    default:
        result = "not ten";
}
```

Python:
```py
match x + y:
    case 10:
        result = 'ten'
    case _:
        result = 'not ten'
```


## Test case: no default case

JavaScript:
```js
switch (status) {
    case "ok":
        result = true;
        break;
    case "fail":
        result = false;
        break;
}
```

Python:
```py
match status:
    case 'ok':
        result = True
    case 'fail':
        result = False
```

## Test case: default in the middle with fallthrough

JavaScript:
```js
switch (value) {
    case 1:
        first();
    default:
        fallback();
    case 2:
        last();
        break;
}
```

Python:
```py
match value:
    case 1:
        first()
        fallback()
        last()
    case 2:
        last()
    case _:
        fallback()
        last()
```

## Test case: continue in switch inside loop

JavaScript:
```js
for (const value of values) {
    switch (value) {
        case 1:
            log("one");
            continue;
        case 2:
            log("two");
            break;
    }
    afterSwitch();
}
```

Python:
```py
for value in values:
    match value:
        case 1:
            log('one')
            continue
        case 2:
            log('two')
    afterSwitch()
```

## Test case: empty default
JavaScript:
```js
switch (status) {
    case "ok":
        result = true;
        break;
    default:
}
```

Python:
```py
match status:
    case 'ok':
        result = True
    case _:
        ...
```

## Test case: empty switch
JavaScript:
```js
switch (status) {
    case "ok":
        break;
    default:
}
```

Python:
```py
match status:
    case 'ok':
        ...
    case _:
        ...
```


## Test case: nested switch

JavaScript:
```js
switch (type) {
    case "A":
        switch (subtype) {
            case 1:
                result = "A1";
                break;
            default:
                result = "A-other";
        }
        break;
    default:
        result = "other";
}
```

Python:
```py
match type:
    case 'A':
        match subtype:
            case 1:
                result = 'A1'
            case _:
                result = 'A-other'
    case _:
        result = 'other'
```