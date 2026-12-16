## Test case: tenary expression
JavaScript:
```js
let tmp = flag == true ? 10: 0;
```

Python:
```py
tmp = 10 if flag == True else 0
```


## Test case: ternary with assignment in condition
JavaScript:
```js
let result = (match = parser.find(text)) ? match[1] : "";
```

Python:
```py
result = match[1] if (match := parser.find(text)) else ''
```