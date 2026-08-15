# reviewgate TypeScript SDK

```ts
import { ReviewgateClient } from '@reviewgate/client'

const client = new ReviewgateClient('http://localhost:8000')
const result = await client.review(diffText, 'my-pr')
console.log(result.verdict, result.score)
```
