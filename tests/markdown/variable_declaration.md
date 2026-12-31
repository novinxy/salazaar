## Test case: undefined value
JavaScript:
```js
var number = undefined;
```

Python:
```py
number = None
```

## Test case: null value
JavaScript:
```js
var number = null;
```

Python:
```py
number = None
```

## Test case: declare - without initialization
JavaScript:
```js
let nothing
```

Python:
```py
nothing = None
```


## Test case: const and let and var are returned to same declaration type
JavaScript:
```js
var num1 = 10;
let num2 = 50;
const text = 'tmp';
```

Python
```py
num1 = 10
num2 = 50
text = 'tmp'

```


## Test case: decimal
JavaScript:
```js
var number = 10;
```

Python:
```py
number = 10
```

## Test case: float
JavaScript:
```js
var number = 1.5;
```

Python:
```py
number = 1.5
```

## Test case: boolean true
JavaScript:
```js
var flag = true
```

Python:
```py
flag = True
```

## Test case: boolean false
JavaScript:
```js
var flag = false
```

Python:
```py
flag = False
```

## Test case: string
JavaScript:
```js
var text = 'Hello world';
```

Python:
```py
text = 'Hello world'
```

## Test case: list
JavaScript:
```js
var collection = [1, 2, 3];
```

Python:
```py
collection = [1, 2, 3]
```

## Test case: list of variables
JavaScript:
```js
var collection = [var1, var2, var3];
```

Python:
```py
collection = [var1, var2, var3]
```

## Test case: objects
JavaScript:
```js
var collection = {'key1': 'value1', 'key2': 'value2'};
```

Python:
```py
collection = {'key1': 'value1', 'key2': 'value2'}
```

## Test case: objects with unquoted keys
JavaScript:
```js
var collection = {key1: 'value1', key2: 2};
```

Python:
```py
collection = {'key1': 'value1', 'key2': 2}
```

## Test case: objects with nested unquoted keys
JavaScript:
```js
const obj = {outer: {inner: 1}};
```

Python:
```py
obj = {'outer': {'inner': 1}}
```

## Test case: objects with shorthand properties
JavaScript:
```js
const obj = {a, b};
```

Python:
```py
obj = {'a': a, 'b': b}
```

## Test case: objects with computed keys
JavaScript:
```js
const obj = {[key]: 1, [a + b]: 2};
```

Python:
```py
obj = {key: 1, a + b: 2}
```

## Test case: objects with keyword and builtin keys
JavaScript:
```js
const obj = {null: 1, true: 2, String: 3, class: 4, $foo: 5};
```

Python:
```py
obj = {'null': 1, 'true': 2, 'String': 3, 'class': 4, '$foo': 5}
```

## Test case: objects with numeric keys
JavaScript:
```js
const obj = {1: 'a', 2.5: 'b'};
```

Python:
```py
obj = {1: 'a', 2.5: 'b'}
```

## Test case: list of objects
JavaScript:
```js
var collection = [{'key1': '1st', 'key2': 2}, {'key3': true, 'key4': [1, 2, 3]}];
```

Python:
```py
collection = [{'key1': '1st', 'key2': 2}, {'key3': True, 'key4': [1, 2, 3]}]
```

## Test case: multiple declarations unpacked as tuple
JavaScript:
```js
var [number, flag] = [10, true]
```

Python:
```py
number, flag = (10, True)
```

## Test case: multiple declarations split with comma
JavaScript:
```js
let x = 20, y = 30, z = 40;
```

Python:
```py
x = 20
y = 30
z = 40
```

## Test case: multiple assigments split with comma - sequenceExpression
JavaScript:
```js
x = 20, y = 30, z = 40;
```

Python:
```py
x = 20
y = 30
z = 40
```

## Test case: multiple declarations with assignment
JavaScript:
```js
let x = y = z = 10
```

Python:
```py
x = y = z = 10
```


## Test case: multiple declarations then multi assignment
JavaScript:
```js
let x = y = z;
x = y = z = 10;
```

Python:
```py
x = y = z
x = y = z = 10
```

## Test case: assignment expression
JavaScript:
```js
flag = true
```

Python:
```py
flag = True
```

## Test case: multi assignment expression in line
JavaScript:
```js
flag = flag1 = flag2
```

Python:
```py
flag = flag1 = flag2
```

## Test case: multi declaration without initialization is initialized with null value
JavaScript:
```js
let x, y, t, r, e;
```

Python:
```py
x = None
y = None
t = None
r = None
e = None
```
