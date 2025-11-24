from browser_use import Agent, Browser, ChatBrowserUse
import asyncio

async def example():
    browser = Browser(
        # use_cloud=True,  # enable this if you want cloud browser instead of local Chromium
    )

    llm = ChatBrowserUse()

    agent = Agent(
        task="go online use google maps and search for hampi city  in india and then select" \
        " the best hotel having best rating with low prize then provide me there contact details , name and location ",
        llm=llm,
        browser=browser,
    )

    history = await agent.run()
    print(history)

if __name__ == "__main__":
    asyncio.run(example())
