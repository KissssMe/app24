# Tests for CSV parsing module

import pytest
from src.csvparse import split_fields, parse_row


class TestSplitFields:
    """Tests for split_fields function."""
    
    def test_simple(self):
        """Simple comma-separated values."""
        result = split_fields("apple,banana,cherry")
        assert result == ["apple", "banana", "cherry"]
    
    def test_with_spaces(self):
        """Fields with leading/trailing spaces."""
        result = split_fields(" alpha , beta , gamma ")
        assert result == ["alpha", "beta", "gamma"]
    
    def test_quoted_simple(self):
        """Simple quoted field."""
        result = split_fields('one,"two",three')
        assert result == ["one", "two", "three"]
    
    def test_quoted_with_comma(self):
        """Quoted field containing comma."""
        result = split_fields('start,"hello, world",end')
        assert result == ["start", "hello, world", "end"]
    
    def test_escaped_quote(self):
        """Field with escaped quote character."""
        # In CSV, "" inside quotes represents a literal "
        result = split_fields('x,"say ""hello""",y')
        assert result == ["x", 'say "hello"', "y"]
    
    def test_escaped_quote_simple(self):
        """Simple escaped quote."""
        result = split_fields('a,"b""c",d')
        assert result == ["a", 'b"c', "d"]
    
    def test_many_fields(self):
        """Handle rows with many fields."""
        result = split_fields("a,b,c,d,e,f,g,h,i,j,k,l")
        assert len(result) == 12
        assert result[-1] == "l"
    
    def test_eleven_fields(self):
        """Eleven fields should all be present."""
        result = split_fields("1,2,3,4,5,6,7,8,9,10,11")
        assert result == ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"]


class TestParseRow:
    """Tests for parse_row function."""
    
    def test_count_simple(self):
        """Count fields in simple row."""
        result = parse_row("a,b,c,d")
        assert result['count'] == 4
    
    def test_count_quoted(self):
        """Count fields with quoted content."""
        result = parse_row('first,"second,third",fourth')
        assert result['count'] == 3
        assert result['fields'] == ["first", "second,third", "fourth"]
    
    def test_count_many(self):
        """Count many fields."""
        result = parse_row("f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12")
        assert result['count'] == 12
