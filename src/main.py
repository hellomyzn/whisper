"""Entry point"""
#########################################################
# Builtin packages
#########################################################
# (None)

#########################################################
# 3rd party packages
#########################################################
# (None)

#########################################################
# Own packages
#########################################################
from common.log import initialize_logger


def main():
    """main"""
    initialize_logger()
    import whisper
    model = whisper.load_model("base")
    result = model.transcribe("./src/mp3/test.mp3")
    print(result["text"])
    print(result["language"])


if __name__ == "__main__":
    main()
