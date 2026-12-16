## Test case: while loop
JavaScript:
```js
while (true) {
    var i = 10;
}
```

Python:
```py
while True:
    i = 10
```

## Test case: do-while loop
JavaScript:
```js
do {
  i += 1;
  result += i;
} while (i < 5);
```

Python:
```py
i += 1
result += i
while i < 5:
    i += 1
    result += i

```

### Test case: while loop real example
JavaScript:
```js
var factory = new Factory()
var Values = []
var result
while ((result = factory.get()) != null)
    Values.push(result[2])
```

Python:
```py
factory = Factory()
Values = []
result = None
while (result := factory.get()) is not None:
    Values.append(result[2])
```

## Test case: while loop with assignment as condition
JavaScript:
```js
while (line = reader.readLine()) {
    lines.push(line)
}
```

Python:
```py
while (line := reader.readLine()):
    lines.append(line)
```