#!/usr/bin/env python3
"""
Script om alle tests van de MCP Server Grist uit te voeren.
"""
import unittest
import sys
import os
import argparse

# Voeg de bovenliggende directory toe aan het pad om modules te importeren
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def run_tests(test_type=None, verbosity=2):
    """
    Voert de opgegeven tests uit.
    
    Args:
        test_type: Het type tests om uit te voeren ('unit', 'integration', 'all')
        verbosity: Detailniveau van testrapporten (1=minimaal, 2=normaal, 3=gedetailleerd)
    """
    if test_type == 'unit':
        # Voer alleen unit tests uit
        test_suite = unittest.defaultTestLoader.discover('.', pattern='test_*.py', top_level_dir='tests')
        # Sluit integratietests uit
        filtered_suite = unittest.TestSuite()
        for suite in test_suite:
            for test in suite:
                if 'test_integration' not in str(test):
                    filtered_suite.addTest(test)
        unittest.TextTestRunner(verbosity=verbosity).run(filtered_suite)
    
    elif test_type == 'integration':
        # Voer alleen integratietests uit
        test_suite = unittest.defaultTestLoader.discover('.', pattern='test_integration.py', top_level_dir='tests')
        unittest.TextTestRunner(verbosity=verbosity).run(test_suite)
    
    else:  # 'all'
        # Voer alle tests uit
        test_suite = unittest.defaultTestLoader.discover('.', pattern='test_*.py', top_level_dir='tests')
        unittest.TextTestRunner(verbosity=verbosity).run(test_suite)

if __name__ == '__main__':
    # Configureer commandoreargumenten
    parser = argparse.ArgumentParser(description='Voer de tests uit voor de MCP Server Grist.')
    parser.add_argument(
        '--type',
        choices=['unit', 'integration', 'all'],
        default='all',
        help='Type tests om uit te voeren (unit, integration, all)'
    )
    parser.add_argument(
        '--verbosity',
        type=int,
        choices=[1, 2, 3],
        default=2,
        help='Detailniveau van testrapporten (1=minimaal, 2=normaal, 3=gedetailleerd)'
    )
    
    args = parser.parse_args()
    
    # Voer de tests uit
    run_tests(args.type, args.verbosity)
