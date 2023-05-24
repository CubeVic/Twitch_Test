# Twitch Home Test

## CI status: [![pre-commit.ci status](https://results.pre-commit.ci/badge/github/CubeVic/Twitch_Test/main.svg)](https://results.pre-commit.ci/latest/github/CubeVic/Twitch_Test/main)

## Made with: ![Python](https://img.shields.io/badge/Python-code-blueviolet?style=for-the-badge&logo=python&logoColor=white&color=9900FF) ![selenium](https://img.shields.io/badge/selenium-framework-blueviolet?style=for-the-badge&logo=selenium&logoColor=white&color=9900FF)

## Description
> By default, it uses the mobile emulator of a iPhone XR

Contains three files:

* `page_object`: A file that contain the locations and allow an easy call from the other files, it allows re-usage of the same code with minimal changes.
* `utils`: contains extra functions that help with specific task, and they are not necessarily related with the test case.
* `TestDrive`: The Implementation of the test case, it contains a class with the functions to execute the test case steps..
* `main`: the steps of the test case.

## How to run
It requires the follow libraries.

* selenium>=4.3.0
* webdriver-manager>=3.8.0

## Test Case Description
1. Go to https://www.twitch.tv
2. Click in Search button.
3. Search for "Monster Hunter World".
4. Switch to Channels tab.
5. Scroll down 3 times.
6. Search for "CervelloneRe" if no find choose random channel.
7. Close lightweight modal message.
8. If present click in start watching (Content Warning).
9. Wait for 5 seconds.
10. Take snapshot.

## ScreenCast
![ScreenCast](images/screencast.gif)


testing 