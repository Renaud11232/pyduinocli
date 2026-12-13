from . import *


class TestCompletionCommand(TestBase):

    def test_completion(self):
        self.assertRaises(pyduinocli.ArduinoError, self._arduino.completion, pyduinocli.Shell.BASH)


if __name__ == '__main__':
    unittest.main()
