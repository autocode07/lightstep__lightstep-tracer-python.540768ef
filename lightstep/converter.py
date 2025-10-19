from abc import ABCMeta, abstractmethod


class Converter(object):
    """Converter is a simple abstract interface for converting span data to wire compatible formats for the Satellites.
    """
    __metaclass__ = ABCMeta

    @abstractmethod
    def create_auth(self, access_token):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def create_runtime(self, component_name, tags, guid):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def create_span_record(self, span, guid):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def append_attribute(self, span_record, key, value):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def append_join_id(self, span_record, key, value):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def append_log(self, span_record, log):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def create_report(self, runtime, span_records):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def combine_span_records(self, report_request, span_records):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def num_span_records(self, report_request):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def get_span_records(self, report_request):
        """TODO: Implement this function"""
        pass

    @abstractmethod
    def get_span_name(self, span_record):
        """TODO: Implement this function"""
        pass
