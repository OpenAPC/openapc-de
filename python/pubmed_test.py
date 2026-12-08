#!/usr/bin/env python3
# -*- coding: UTF-8 -*-

"""
Look up a DOI in Europe PMC or NIH.

This script obtains possible PMCIDs/PMIDs for a DOI.
"""

import argparse

import openapc_toolkit as oat

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("doi", help="A DOI to look up in pubmed.")
    parser.add_argument("-t", "--test", action="store_true", help="Test different APIs")
    args = parser.parse_args()

    oat.print_c("Obtaining IDs from NIH...")
    res = oat.get_pubmed_metadata_from_nih(args.doi)
    if res["success"]:
        for key, value in res["data"].items():
            print(key, ":", value)
    else:
        print(res["error_msg"])
    if args.test:
        oat.print_c("Obtaining IDs from Europe PMC...")
        res = oat.get_pubmed_metadata_from_europepmc(args.doi)
        if res["success"]:
            for key, value in res["data"].items():
                print(key, ":", value)
        else:
            print(res["error_msg"])

if __name__ == '__main__':
    main()
