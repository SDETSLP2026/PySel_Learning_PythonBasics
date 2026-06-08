# import logging
# from warnings import deprecated
#
#
# class TestLoggers:
#
#     def test_logging(self):
#         logs = logging.getLogger(__name__)
#         logs.warn("This is a warning message with warn method.") - The 'warn' method is deprecated, use 'warning' instead
#         logs.warning("This is a warning message with warning method.")
#         logs.error("This is error log.")
#         logs.critical("This is critical log.")
#         logs.debug("This is debug log.")
#         logs.info("This is info log.")
#
# tl = TestLoggers()
# tl.test_logging()