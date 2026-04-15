class RetryHandler1:
    async def retry(self, func, retries=3):
        for _ in range(retries):
            try:
                return await func()
            except Exception as e:
                print("Retrying...", e)
        raise Exception("Failed after retries")
