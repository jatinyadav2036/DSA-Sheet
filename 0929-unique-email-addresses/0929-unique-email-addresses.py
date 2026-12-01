
class Solution(object):
    def numUniqueEmails(self, emails):
        """
        :type emails: List[str]
        :rtype: int
        """
        unique = set()

        for email in emails:
            local, domain = email.split('@')

            # Ignore everything after '+'
            local = local.split('+')[0]

            # Remove all dots from local name
            local = local.replace('.', '')

            # Combine local name and domain
            unique.add(local + '@' + domain)

        return len(unique)
