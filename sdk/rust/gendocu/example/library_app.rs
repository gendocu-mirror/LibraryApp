// @generated
/// You can delete a book using multiple selectors
/// \[Example\]{"selector": {"isbn": "978-3-16-148410-0"}}
/// \[Example\]{"selector": {"title": "The Shining"}}
#[allow(clippy::derive_partial_eq_without_eq)]
#[derive(Clone, PartialEq, ::prost::Message)]
pub struct DeleteBookRequest {
    #[prost(oneof="delete_book_request::Selector", tags="1, 2")]
    pub selector: ::core::option::Option<delete_book_request::Selector>,
}
/// Nested message and enum types in `DeleteBookRequest`.
pub mod delete_book_request {
    #[allow(clippy::derive_partial_eq_without_eq)]
#[derive(Clone, PartialEq, ::prost::Oneof)]
    pub enum Selector {
        /// ISBN
        #[prost(string, tag="1")]
        Isbn(::prost::alloc::string::String),
        /// Book title - exact match
        #[prost(string, tag="2")]
        Title(::prost::alloc::string::String),
    }
}
/// RPC returns a list of books available in the library. Keep in mind that a response might be large.
/// \[Example\] {"books": [
///   {"isbn": "978-0-74-753274-3", "title": "Harry Potter and the Philosopher's Stone", "author": {"first_name": "J.K.", "last_name": "Rowling"}},
///   {"isbn": "978-0-54-501022-1", "title": "Harry Potter and the Deathly Hallows", "author": {"first_name": "J.K.", "last_name": "Rowling"}}
/// ]}
#[allow(clippy::derive_partial_eq_without_eq)]
#[derive(Clone, PartialEq, ::prost::Message)]
pub struct ListBookResponse {
    #[prost(message, repeated, tag="1")]
    pub books: ::prost::alloc::vec::Vec<Book>,
}
/// The simplified structure represents a single book.
/// \[Example\]{"isbn": "978-3-16-148410-0", "title": "The Shining", "author": {"first_name": "Stephen", "last_name": "King"}}
#[allow(clippy::derive_partial_eq_without_eq)]
#[derive(Clone, PartialEq, ::prost::Message)]
pub struct Book {
    /// unique identifier
    #[prost(string, tag="1")]
    pub isbn: ::prost::alloc::string::String,
    #[prost(string, tag="2")]
    pub title: ::prost::alloc::string::String,
    /// single book author
    #[prost(message, optional, tag="3")]
    pub author: ::core::option::Option<Author>,
}
/// \[Example\]{"first_name": "Stephen", "last_name": "King"}
#[allow(clippy::derive_partial_eq_without_eq)]
#[derive(Clone, PartialEq, ::prost::Message)]
pub struct Author {
    #[prost(string, tag="1")]
    pub first_name: ::prost::alloc::string::String,
    #[prost(string, tag="2")]
    pub last_name: ::prost::alloc::string::String,
}
include!("library_app.tonic.rs");
// @@protoc_insertion_point(module)
