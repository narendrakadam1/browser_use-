from browser_use import Agent, Browser, ChatBrowserUse
import asyncio

async def example():
    browser = Browser(
        # use_cloud=True,  # enable this if you want cloud browser instead of local Chromium
    )

    llm = ChatBrowserUse()

    agent = Agent(
        task="go online on amazon india  shpping  website  and then order a 5g smart phone having 128gb storage  4ormore gb ram ," \
        " 32mega pixal or more camera  , choose the low price and more rating and positive review  phone and add to my cart ",
        llm=llm,
        browser=browser,
    )

    history = await agent.run()
    print(history)

if __name__ == "__main__":
    asyncio.run(example())
