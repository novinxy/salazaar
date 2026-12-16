## Test case: anonymous function to python lambda
JavaScript:
```js
const squares = numbers.map(function(x, y) { x + y });
```

Python:
```py
squares = numbers.map(lambda x, y: x + y)
```

## Test case: long anonymous function to python local function
JavaScript:
```js
const squares = numbers.map(function(x, y) {
    const tmp = x + y
    return tmp
});
```

Python:
```py

def local_anonymous_func(x, y):
    tmp = x + y
    return tmp
squares = numbers.map(local_anonymous_func)
```

## Test case: empty anonymous function to python lambda
JavaScript:
```js
const squares = numbers.map(function(x, y) { });
```

Python:
```py
squares = numbers.map(lambda x, y: ...)
```


## Test case: function with comment inside
JavaScript:
```js
Call(function()
{
  Click()
  // Super comment
  Wait()

}, 
// comment about data
startupFromNoahCounterName);

```

Python:
```py
def local_anonymous_func():
    Click()
    # Super comment
    Wait()
# comment about data
Call(local_anonymous_func, startupFromNoahCounterName)
```
