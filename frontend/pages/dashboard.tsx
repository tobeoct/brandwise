import {
  Box,
  Container,
  Heading,
  VStack,
  HStack,
  Button,
  Card,
  CardBody,
  Text,
  SimpleGrid,
  Stat,
  StatLabel,
  StatNumber,
  useToast,
} from '@chakra-ui/react'
import { useState, useEffect } from 'react'
import { useRouter } from 'next/router'
import Link from 'next/link'

interface Company {
  id: number
  name: string
  industry: string
}

export default function Dashboard() {
  const [companies, setCompanies] = useState<Company[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const toast = useToast()
  const router = useRouter()

  useEffect(() => {
    const token = localStorage.getItem('token')
    if (!token) {
      router.push('/auth/login')
      return
    }

    loadCompanies()
  }, [router])

  const loadCompanies = async () => {
    try {
      // For this demo, we'll create a default company if none exists
      const demoCompany = { id: 1, name: 'Demo Company', industry: 'Technology' }
      setCompanies([demoCompany])
    } catch (error) {
      toast({
        title: 'Error',
        description: 'Failed to load companies',
        status: 'error',
        duration: 5000,
      })
    } finally {
      setIsLoading(false)
    }
  }

  const createNewCompany = () => {
    router.push('/onboarding/company')
  }

  if (isLoading) {
    return (
      <Container maxW="container.xl" py={8}>
        <Text>Loading...</Text>
      </Container>
    )
  }

  return (
    <Container maxW="container.xl" py={8}>
      <VStack spacing={8} align="stretch">
        {/* Header */}
        <HStack justify="space-between">
          <Heading size="lg">Dashboard</Heading>
          <Button colorScheme="blue" onClick={createNewCompany}>
            + New Company
          </Button>
        </HStack>

        {/* Stats */}
        <SimpleGrid columns={{ base: 1, md: 4 }} spacing={6}>
          <Card>
            <CardBody>
              <Stat>
                <StatLabel>Companies</StatLabel>
                <StatNumber>{companies.length}</StatNumber>
              </Stat>
            </CardBody>
          </Card>
          <Card>
            <CardBody>
              <Stat>
                <StatLabel>Content Generated</StatLabel>
                <StatNumber>-</StatNumber>
              </Stat>
            </CardBody>
          </Card>
          <Card>
            <CardBody>
              <Stat>
                <StatLabel>Campaigns</StatLabel>
                <StatNumber>-</StatNumber>
              </Stat>
            </CardBody>
          </Card>
          <Card>
            <CardBody>
              <Stat>
                <StatLabel>Engagement Rate</StatLabel>
                <StatNumber>-</StatNumber>
              </Stat>
            </CardBody>
          </Card>
        </SimpleGrid>

        {/* Companies */}
        <Box>
          <Heading size="md" mb={4}>Your Companies</Heading>
          <SimpleGrid columns={{ base: 1, md: 2, lg: 3 }} spacing={6}>
            {companies.map((company) => (
              <Card key={company.id} cursor="pointer" _hover={{ shadow: 'md' }}>
                <CardBody>
                  <VStack align="start" spacing={3}>
                    <Heading size="sm">{company.name}</Heading>
                    <Text color="gray.600">{company.industry}</Text>
                    <HStack spacing={2}>
                      <Link href={`/content/generate?company=${company.id}`}>
                        <Button size="sm" colorScheme="blue">
                          Generate Content
                        </Button>
                      </Link>
                      <Link href={`/onboarding/brand?company=${company.id}`}>
                        <Button size="sm" variant="outline">
                          Brand Setup
                        </Button>
                      </Link>
                    </HStack>
                  </VStack>
                </CardBody>
              </Card>
            ))}
          </SimpleGrid>
        </Box>
      </VStack>
    </Container>
  )
}