# CRUD_Python_Module.py
# Reusable CRUD (Create, Read, Update, Delete) module for the Austin Animal
# Center (AAC) outcomes collection stored in MongoDB.
# Author: Abdel S Ortiz - CS-340 Client/Server Development

from urllib.parse import quote_plus

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """CRUD operations for the animals collection in MongoDB."""

    def __init__(self, username, password, host='localhost', port=27017,
                 database='aac', collection='animals'):
        """Open an authenticated connection to the given database and collection.

        Credentials are passed in by the caller so they are never hard-coded
        in this module.
        """
        # Escape the credentials so special characters do not break the URI
        uri = 'mongodb://%s:%s@%s:%d/?authSource=admin' % (
            quote_plus(username), quote_plus(password), host, port)

        # Initialize the client and select the database and collection
        self.client = MongoClient(uri)
        self.database = self.client[database]
        self.collection = self.database[collection]

        # Verify the credentials right away (connections are lazy otherwise)
        try:
            self.client.admin.command('ping')
            print('Authenticated to MongoDB as %s' % username)
        except PyMongoError as error:
            print('Connection/authentication failed: %s' % error)
            raise

    def _next_record_number(self):
        """Return the next available rec_num (highest existing value + 1)."""
        # Sort by rec_num descending and take only the highest one
        last = self.collection.find_one(
            {'rec_num': {'$exists': True}},
            sort=[('rec_num', -1)],
            projection={'rec_num': 1})
        return (last['rec_num'] + 1) if last else 1

    def create(self, data):
        """Insert one document (C in CRUD).

        :param data: dictionary of key/value pairs accepted by insert_one()
        :return: True if the insert succeeded, otherwise False
        """
        # Reject empty or non-dictionary input before touching the database
        if not data or not isinstance(data, dict):
            print('create(): data must be a non-empty dictionary')
            return False
        try:
            # Assign the next record number when the caller did not supply one
            if 'rec_num' not in data:
                data['rec_num'] = self._next_record_number()
            result = self.collection.insert_one(data)
            # acknowledged is True when MongoDB confirms the write
            return result.acknowledged
        except PyMongoError as error:
            print('create() failed: %s' % error)
            return False

    def read(self, query):
        """Query documents (R in CRUD).

        :param query: dictionary with the key/value lookup pair(s) for find()
        :return: list of matching documents, or an empty list on failure
        """
        # Validate the lookup before sending it to the driver
        if query is None or not isinstance(query, dict):
            print('read(): query must be a dictionary')
            return []
        try:
            # find() returns a cursor; list() iterates it into a Python list
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as error:
            print('read() failed: %s' % error)
            return []

    def update(self, query, data):
        """Update document(s) that match a lookup (U in CRUD).

        :param query: dictionary with the key/value lookup pair(s) for the
            MongoDB driver find / update filter
        :param data: dictionary of key/value pairs acceptable to update_many().
            A plain field dictionary is applied with $set. An update document
            that already includes an operator (for example $set or $inc) is
            passed through unchanged.
        :return: number of documents modified in the collection, or 0 on failure
        """
        # Reject a missing or non-dictionary filter so a bad call cannot
        # match the whole collection
        if not query or not isinstance(query, dict):
            print('update(): query must be a non-empty dictionary')
            return 0
        if not data or not isinstance(data, dict):
            print('update(): data must be a non-empty dictionary')
            return 0
        try:
            # Use the caller's update document when it already has an operator
            if any(str(key).startswith('$') for key in data):
                update_doc = data
            else:
                update_doc = {'$set': data}
            result = self.collection.update_many(query, update_doc)
            # modified_count is the number of documents actually changed
            return result.modified_count
        except PyMongoError as error:
            print('update() failed: %s' % error)
            return 0

    def delete(self, query):
        """Remove document(s) that match a lookup (D in CRUD).

        :param query: dictionary with the key/value lookup pair(s) for the
            MongoDB driver find / delete filter
        :return: number of documents removed from the collection, or 0 on failure
        """
        # Reject a missing or empty filter so this method never deletes
        # the entire collection by accident
        if not query or not isinstance(query, dict):
            print('delete(): query must be a non-empty dictionary')
            return 0
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print('delete() failed: %s' % error)
            return 0

