# import asyncio
# from contextlib import asynccontextmanager



# with open("data.txt", "r") as file, open("out.txt", "w") as outfile:
#     data = file.read()
#     outfile.write(data.upper())
#     print(data,"Data written in out.txt")


# @asynccontextmanager
# async def make_connection(name):
#     print(f"Connecting... {name}")
#     yield name
#     print(f"Connected! {name}")


# async def main():
#     async with make_connection("18235s") as conn:
#         print(f"Using connection: {conn}")
#         await asyncio.sleep(2)


# asyncio.run(main())


import asyncio
from contextlib import AsyncExitStack


# class AsyncManager:
#     async def __aenter__(self):
#         print("Setup (async)")
#         await asyncio.sleep(1) #simulating async step
#         return "Async Resource"
    
#     async def __aexit__(self, exc_type, exc_val, exc_tb):
#         print("Cleanup (async)")
#         await asyncio.sleep(1) #simulating async cleanup

# # Using the async Context Manager
# async def main():
#     async with AsyncManager() as res:
#         print("Using", res)
#         await asyncio.sleep(1) # simulate async work

# asyncio.run(main())


async def get_connection(name):
    class Ctx():
        async def __aenter__(self):
            print(f"Connecting... {name}")
            return name
        async def __aexit__(self,exc_type, exc_val, exc_tb):
            print(f"Connection Closed! {name}")
    return Ctx()

# async def main():
#     async with await get_connection("A") as a:
#         async with await get_connection("B") as b:
#             print(f"Connection established between: {a} and {b}")

# asyncio.run(main())


async def main():
    
    async with AsyncExitStack() as stack:

        # async def customCleanup():
        #     print("Custom cleanup logic here")
        # stack.push_async_callback(customCleanup)

        a = await stack.enter_async_context(await get_connection("A"))
        if a == "A":
            b = await stack.enter_async_context(await get_connection("B"))
            print(f"Hey Connecting: {a} and {b}")


        
        print(f"Doing work with {a} {f'and {b} .' if a=="A" else " ."}")  
        async def customCleanup():
            print("Custom cleanup logic here")
        stack.push_async_callback(customCleanup)
        await asyncio.sleep(5)

        
asyncio.run(main())