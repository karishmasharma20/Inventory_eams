import pytest
# from Pages.p_page import po_without_creationf,user_list
from Pages.Po_without_request import po_without_req,user_list

class Test_Po_with_all_process:
    @pytest.fixture(scope="class", autouse=True)
    def setup_login(self):
        """ Fixture to log in before running test cases """
        po_without_req.login(uid=user_list[0]['User_id'], passw=user_list[0]['Pass'])

    def test_po_request(self):
        po_without_req.link_w_req()
        po_without_req.create_purchase_order()

