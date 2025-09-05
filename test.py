#!/usr/bin/env python3
# tests/main.py
# Owned and created by: pcannon09

import sys
import build.argx_py as argx

licenseStr = """ArgX  Copyright (C) 2025  pcannon09
This program comes with ABSOLUTELY NO WARRANTY; for details type `./run.sh --help'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `./run.sh --help' for details.
"""

def main():
    doc_str = ""

    mainArgx = argx.Argx("main-args", sys.argv)

    # Setup mainArgx
    helpOption = argx.ARGXOptions()
    versionOption = argx.ARGXOptions()
    styleOption = argx.ARGXOptions()
    helpTestOption = argx.ARGXOptions()  # Placeholder for future

    helpOption.id = "help"
    helpOption.param = "--help"
    helpOption.sparam = "-h"
    helpOption.info = "Show this help"
    helpOption.hasSubParams = True

    versionOption.id = "version"
    versionOption.param = "--version"
    versionOption.sparam = "-v"
    versionOption.info = "Show version message"
    versionOption.hasSubParams = False

    styleOption.id = "style"
    styleOption.param = "--style"
    styleOption.sparam = "-s"
    styleOption.info = "Set the style of the documentation (simple OR professional)"
    styleOption.hasSubParams = True

    # Suboptions
    versionSubOption = argx.ARGXOptions()
    messageSubOption = argx.ARGXOptions()
    styleSubOptionSimple = argx.ARGXOptions()
    styleSubOptionPro = argx.ARGXOptions()

    versionSubOption.id = "version"
    versionSubOption.param = "version"
    versionSubOption.sparam = "v"
    versionSubOption.info = "Show version help"
    versionSubOption.hasSubParams = False

    messageSubOption.id = "message"
    messageSubOption.param = "message"
    messageSubOption.sparam = "m"
    messageSubOption.info = "Show a specific message"
    messageSubOption.defaultValue = "Hello world!"
    messageSubOption.hasSubParams = False

    styleSubOptionSimple.id = "style-type"
    styleSubOptionSimple.param = "simple"
    styleSubOptionSimple.info = "Set simple documentation style"
    styleSubOptionSimple.hasSubParams = False

    styleSubOptionPro.id = "style-type"
    styleSubOptionPro.param = "professional"
    styleSubOptionPro.sparam = "pro"
    styleSubOptionPro.info = "Set professional documentation style"
    styleSubOptionPro.hasSubParams = False

    styleOption.subParams.push_back(styleSubOptionSimple)
    styleOption.subParams.push_back(styleSubOptionPro)

    helpOption.subParams.push_back(versionSubOption)
    helpOption.subParams.push_back(messageSubOption)

    versionOption.subParams.push_back(versionSubOption)

    mainArgx.add(helpOption)
    mainArgx.add(versionOption)
    mainArgx.add(styleOption)

    msg = "Simple documentation on how to use the ARGX test"

    # Handle style documentation
    if mainArgx.getParam("style").exists:
        stylePos = mainArgx.getArgIDPos("style")
        if mainArgx.getArgc() > stylePos + 1:
            styleVal = mainArgx.getMainArgs()[stylePos + 1]
            if styleVal == "simple":
                doc_str = mainArgx.createDocs(argx.ARGXStyle_Simple, "-- Docs ----", msg)
            elif styleVal in ("pro", "professional"):
                doc_str = mainArgx.createDocs(argx.ARGXStyle_Professional, "-- Docs ----", msg)
        else:
            print("Set one of those two values:")
            print("* simple")
            print("* professional")
            print("NOTE: You can code your own documentation by overriding the Argx::createDocs() function")
            return 1
    else:
        doc_str = mainArgx.createDocs(argx.ARGXStyle_Professional, "-- Docs ----", msg)

    # Show docs if no args
    if mainArgx.getArgc() <= 1:
        print(doc_str)
        return 0

    # Handle help
    if mainArgx.getParam("help").exists:
        helpParam = mainArgx.getParam("help")

        if mainArgx.getSubParam(helpParam, "version"):
            print("For more information, call the following parameter: `--version`")
        elif mainArgx.getSubParam(helpParam, "message"):
            pos = mainArgx.getArgIDPos("help")
            if mainArgx.getArgc() > pos + 1:
                print(mainArgx.getSubValue("message")[0])
            else:
                print("Enter a message in the third parameter as a string")

        print(doc_str)
        print(licenseStr)

    # Handle version
    if mainArgx.getParam("version").exists:
        print("ARGX Version information:")
        print(f"Version: {argx.ARGX_VERSION_MAJOR}.{argx.ARGX_VERSION_MINOR}.{argx.ARGX_VERSION_PATCH} {argx.ARGX_VERSION_STATE}")
        print(f"Version Standard: {argx.ARGX_VERSION_STD}")
        print(f"Development Type: {'DEV' if argx.ARGX_DEV else 'PRODUCTION'}")

    # Handle unknown args
    if not mainArgx.compareArgs(mainArgx.getOptions(), mainArgx.getMainArgs()):
        wrongArgPos = mainArgx.getWrongArgs(mainArgx.getMainArgs())
        arg = mainArgx.getMainArgs()[wrongArgPos] if wrongArgPos >= 0 else "<UNKNOWN>"
        print(f"[ ARGX ] Unknown option `{arg}`")
        print(f"[ ARGX ] Had a param error as {'normal parameter' if wrongArgPos >= 0 else 'sub parameter'}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())

