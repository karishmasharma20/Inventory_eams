import pytest
# from Pages.p_page import po_without_creationf,user_list
from Pages.po_without_quotation import po_without,user_list,Requisition

class Test_Po_with_all_process:
    @pytest.fixture(scope="class", autouse=True)
    def setup_login(self):
        """ Fixture to log in before running test cases """
        po_without.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])

    def test_requisition_creation(self):
        po_without.link()
        po_without.create_request()
        po_without.both_url()

    def test_it_approval(self):
        po_without.it_approval(id=Requisition[0])

    def test_account_approval(self):
        po_without.account_approval(id=Requisition[0])

    def test_po_without_quotation(self):
        po_without.link_w()
        po_without.create_po_without()
