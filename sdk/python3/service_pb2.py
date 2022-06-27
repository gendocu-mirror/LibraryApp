"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import message as _message
from google.protobuf import reflection as _reflection
from google.protobuf import symbol_database as _symbol_database
_sym_db = _symbol_database.Default()
from google.protobuf import empty_pb2 as google_dot_protobuf_dot_empty__pb2
from .google.api import annotations_pb2 as google_dot_api_dot_annotations__pb2
DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\rservice.proto\x12\x1bgendocu.example.library_app\x1a\x1bgoogle/protobuf/empty.proto\x1a\x1cgoogle/api/annotations.proto"@\n\x11DeleteBookRequest\x12\x0e\n\x04isbn\x18\x01 \x01(\tH\x00\x12\x0f\n\x05title\x18\x02 \x01(\tH\x00B\n\n\x08selector"D\n\x10ListBookResponse\x120\n\x05books\x18\x01 \x03(\x0b2!.gendocu.example.library_app.Book"X\n\x04Book\x12\x0c\n\x04isbn\x18\x01 \x01(\t\x12\r\n\x05title\x18\x02 \x01(\t\x123\n\x06author\x18\x03 \x01(\x0b2#.gendocu.example.library_app.Author"/\n\x06Author\x12\x12\n\nfirst_name\x18\x01 \x01(\t\x12\x11\n\tlast_name\x18\x02 \x01(\t2\xce\x02\n\x0bBookService\x12b\n\tListBooks\x12\x16.google.protobuf.Empty\x1a-.gendocu.example.library_app.ListBookResponse"\x0e\x82\xd3\xe4\x93\x02\x08\x12\x06/books\x12u\n\nDeleteBook\x12..gendocu.example.library_app.DeleteBookRequest\x1a!.gendocu.example.library_app.Book"\x14\x82\xd3\xe4\x93\x02\x0e*\x0c/book/{isbn}\x12d\n\nCreateBook\x12!.gendocu.example.library_app.Book\x1a!.gendocu.example.library_app.Book"\x10\x82\xd3\xe4\x93\x02\n"\x05/book:\x01*B/Z-git.gendocu.com/gendocu/LibraryApp.git/sdk/gob\x06proto3')
_DELETEBOOKREQUEST = DESCRIPTOR.message_types_by_name['DeleteBookRequest']
_LISTBOOKRESPONSE = DESCRIPTOR.message_types_by_name['ListBookResponse']
_BOOK = DESCRIPTOR.message_types_by_name['Book']
_AUTHOR = DESCRIPTOR.message_types_by_name['Author']
DeleteBookRequest = _reflection.GeneratedProtocolMessageType('DeleteBookRequest', (_message.Message,), {'DESCRIPTOR': _DELETEBOOKREQUEST, '__module__': 'service_pb2'})
_sym_db.RegisterMessage(DeleteBookRequest)
ListBookResponse = _reflection.GeneratedProtocolMessageType('ListBookResponse', (_message.Message,), {'DESCRIPTOR': _LISTBOOKRESPONSE, '__module__': 'service_pb2'})
_sym_db.RegisterMessage(ListBookResponse)
Book = _reflection.GeneratedProtocolMessageType('Book', (_message.Message,), {'DESCRIPTOR': _BOOK, '__module__': 'service_pb2'})
_sym_db.RegisterMessage(Book)
Author = _reflection.GeneratedProtocolMessageType('Author', (_message.Message,), {'DESCRIPTOR': _AUTHOR, '__module__': 'service_pb2'})
_sym_db.RegisterMessage(Author)
_BOOKSERVICE = DESCRIPTOR.services_by_name['BookService']
if _descriptor._USE_C_DESCRIPTORS == False:
    DESCRIPTOR._options = None
    DESCRIPTOR._serialized_options = b'Z-git.gendocu.com/gendocu/LibraryApp.git/sdk/go'
    _BOOKSERVICE.methods_by_name['ListBooks']._options = None
    _BOOKSERVICE.methods_by_name['ListBooks']._serialized_options = b'\x82\xd3\xe4\x93\x02\x08\x12\x06/books'
    _BOOKSERVICE.methods_by_name['DeleteBook']._options = None
    _BOOKSERVICE.methods_by_name['DeleteBook']._serialized_options = b'\x82\xd3\xe4\x93\x02\x0e*\x0c/book/{isbn}'
    _BOOKSERVICE.methods_by_name['CreateBook']._options = None
    _BOOKSERVICE.methods_by_name['CreateBook']._serialized_options = b'\x82\xd3\xe4\x93\x02\n"\x05/book:\x01*'
    _DELETEBOOKREQUEST._serialized_start = 105
    _DELETEBOOKREQUEST._serialized_end = 169
    _LISTBOOKRESPONSE._serialized_start = 171
    _LISTBOOKRESPONSE._serialized_end = 239
    _BOOK._serialized_start = 241
    _BOOK._serialized_end = 329
    _AUTHOR._serialized_start = 331
    _AUTHOR._serialized_end = 378
    _BOOKSERVICE._serialized_start = 381
    _BOOKSERVICE._serialized_end = 715