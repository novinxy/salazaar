## Test case: increment update
JavaScript:
```js
a++
++b
```

Python:
```py
a += 1
b += 1
```

## Test case: decrement update
JavaScript:
```js
a--
--b
```

Python:
```py
a -= 1
b -= 1
```

## Test case: prefix and postfix update used as a value
JavaScript:
```js
var v = i++
var w = ++j
foo(k--, --m)
```

Python:
```py
i += 1
v = i - 1
j += 1
w = j
k -= 1
m -= 1
foo(k + 1, m)
```

## Test case: update in returned value
JavaScript:
```js
function next() {
    return id++
}
```

Python:
```py
def next():
    id += 1
    return id - 1
```

## Test case: update in loop condition
Note: hoisting changes semantics here - JS increments `cnt` before every check, Python only once.

JavaScript:
```js
while (cnt++ < 10) {
    x()
}
```

Python:
```py
cnt += 1
while cnt - 1 < 10:
    x()
```

## Test case: update in conditional expression branch
Note: hoisting changes semantics here - JS increments `cnt` only when `a` is truthy.

JavaScript:
```js
var v = a ? cnt++ : 0
```

Python:
```py
cnt += 1
v = cnt - 1 if a else 0
```

## Test case: update in arrow function body
Note: hoisting changes semantics here - JS increments `total` on every call, Python once at definition.

JavaScript:
```js
arr.forEach(x => total++)
```

Python:
```py
total += 1
arr.forEach(lambda x: total - 1)
```
