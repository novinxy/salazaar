## Test case: leading comment
JavaScript:
```js
// simple comment
let value = "hello"
```

Python:
```py
# simple comment
value = 'hello'
```

## Test case: multiple comments
JavaScript:
```js
// simple comment
// second comment
let value = "hello"
```

Python:
```py
# simple comment
# second comment
value = 'hello'
```

## Test case: multiline comments
JavaScript:
```js
/* 1 line
2 line
3 line */
let value = "hello"
```

Python:
```py
# 1 line
# 2 line
# 3 line
value = 'hello'
```

## Test case: mixed comments
JavaScript:
```js
// simple comment
/* 1 line
2 line
3 line */
let value = "hello"
```

Python:
```py
# simple comment
# 1 line
# 2 line
# 3 line
value = 'hello'
```

## Test case: more complicated code with comments
JavaScript:
```js
// simple comment
let value = "hello"

/* function hello
returns "hello" */
function hello() {

    if (true) {
        // nested comment
        console.log("hello")
    }

    // inner comment
    return "Hello"
}
```

Python:
```py
# simple comment
value = 'hello'

# function hello
# returns "hello"
def hello():
    if True:
        # nested comment
        console.log('hello')
    # inner comment
    return 'Hello'
```

## Test case: multiple functions and comments stick to functions
JavaScript:
```js
/* function hello
returns "hello" */
function hello() {
    return "Hello"
}

/* function world
returns "world" */
function world() {
    return "world"
}

```

Python:
```py
# function hello
# returns "hello"
def hello():
    return 'Hello'

# function world
# returns "world"
def world():
    return 'world'
```

## Test case: comment inside call arguments
JavaScript:
```js
First();
Second(a,
  // about b
  b);
```

Python:
```py
First()
# about b
Second(a, b)
```

## Test case: comments stick to class and methods
JavaScript:
```js
var a = 1
// about Foo
class Foo {
  // about bar
  bar() { return 1 }
  baz() { return 2 }
}
```

Python:
```py
a = 1

# about Foo
class Foo:

    # about bar
    def bar(self):
        return 1

    def baz(self):
        return 2
```