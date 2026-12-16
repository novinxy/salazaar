## Test case: member expression access property
JavaScript:
```js
hello.world
```

Python:
```py
hello.world
```

## Test case: member expression call function
JavaScript:
```js
hello.world()
```

Python:
```py
hello.world()
```

## Test case: member expression call function with parameter
JavaScript:
```js
hello.world("greet")
```

Python:
```py
hello.world('greet')
```

## Test case: chain function calls get property
JavaScript:
```js
hello().world
```

Python:
```py
hello().world
```

## Test case: chain function calls
JavaScript:
```js
hello().world()
```

Python:
```py
hello().world()
```

## Test case: chain function calls with argument
JavaScript:
```js
hello().world('greet')
```

Python:
```py
hello().world('greet')
```

## Test case: multiple member expression chained
JavaScript:
```js
hello().world('greet').say(true)
```

Python:
```py
hello().world('greet').say(True)
```

## Test case: deeply nested member
JavaScript:
```js
grandparent.parent.child.grandchild
```

Python:
```py
grandparent.parent.child.grandchild
```

## Test case: deeply nested member with call
JavaScript:
```js
grandparent.parent.child.grandchild.greet()
```

Python:
```py
grandparent.parent.child.grandchild.greet()
```

## Test case: computed member call with string key
JavaScript:
```js
hello["world"]()
```

Python:
```py
hello['world']()
```

## Test case: computed member call with arguments
JavaScript:
```js
hello["world"]("greet")
```

Python:
```py
hello['world']('greet')
```

## Test case: computed member call with index
JavaScript:
```js
handlers[0]()
```

Python:
```py
handlers[0]()
```

## Test case: computed member call with expression key
JavaScript:
```js
hello["get" + name]()
```

Python:
```py
hello['get' + name]()
```

## Test case: computed member call on call result
JavaScript:
```js
hello()["world"]()
```

Python:
```py
hello()['world']()
```

## Test case: computed member call as argument
JavaScript:
```js
collection.push(handlers[0]())
```

Python:
```py
collection.append(handlers[0]())
```

## Test case: computed member call with key variable named like list operation
JavaScript:
```js
handlers[push](value)
handlers[join](separator)
handlers[slice](1)
```

Python:
```py
handlers[push](value)
handlers[join](separator)
handlers[slice](1)
```

## Test case: computed member call with key variable named like JSON function
JavaScript:
```js
JSON[parse](text)
```

Python:
```py
JSON[parse](text)
```

## Test case: computed call with string key named like list operation
JavaScript:
```js
collection["push"](1)
```

Python:
```py
collection['push'](1)
```

## Test case: computed call with string key named like JSON function
JavaScript:
```js
JSON["parse"](text)
```

Python:
```py
JSON['parse'](text)
```

## Test case: computed member call with variable key
JavaScript:
```js
handlers[name](value)
```

Python:
```py
handlers[name](value)
```

## Test case: chained computed member calls
JavaScript:
```js
grid[row][col]()
```

Python:
```py
grid[row][col]()
```

## Test case: list operation on computed member
JavaScript:
```js
handlers[0].push(1)
```

Python:
```py
handlers[0].append(1)
```

## Test case: member is called None
```js
Data.None.Call()
```

Python:
```py
getattr(Data, 'None').Call()
```

## Test case: member is called None in hierarchy
JavaScript:
```js
var isSelected = !App.StyleRight.None.IsSelected
```

Python:
```py
isSelected = not getattr(App.StyleRight, 'None').IsSelected
```

## Test case: member named as python keyword
JavaScript:
```js
obj.class.from.Value()
```

Python:
```py
getattr(getattr(obj, 'class'), 'from').Value()
```

## Test case: assignment to member called None
JavaScript:
```js
obj.None = 5
obj.None += 1
```

Python:
```py
setattr(obj, 'None', 5)
setattr(obj, 'None', getattr(obj, 'None') + 1)
```