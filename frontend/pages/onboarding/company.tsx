import {
  Container,
  Heading,
  VStack,
  HStack,
  Button,
  FormControl,
  FormLabel,
  Input,
  Select,
  useToast,
  Card,
  CardBody,
  Text,
} from '@chakra-ui/react'
import { useState } from 'react'
import { useRouter } from 'next/router'

export default function CompanyOnboarding() {
  const [isLoading, setIsLoading] = useState(false)
  const toast = useToast()
  const router = useRouter()

  const [formData, setFormData] = useState({
    name: '',
    industry: 'technology'
  })

  const updateFormData = (field: string, value: string) => {
    setFormData(prev => ({ ...prev, [field]: value }))
  }

  const submitForm = async () => {
    if (!formData.name.trim()) {
      toast({
        title: 'Company name required',
        status: 'warning',
        duration: 3000,
      })
      return
    }

    setIsLoading(true)
    try {
      const response = await fetch('http://localhost:8001/api/v1/companies/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          name: formData.name,
          industry: formData.industry,
        }),
      })

      if (response.ok) {
        const result = await response.json()
        toast({
          title: 'Company created!',
          description: `${result.name} has been created successfully`,
          status: 'success',
          duration: 5000,
        })
        router.push(`/onboarding/brand?company=${result.id}`)
      } else {
        throw new Error('Failed to create company')
      }
    } catch (error) {
      toast({
        title: 'Error',
        description: 'Failed to create company',
        status: 'error',
        duration: 5000,
      })
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <Container maxW="2xl" py={8}>
      <VStack spacing={8}>
        <Heading size="lg">Create New Company</Heading>

        <Text color="gray.600" textAlign="center">
          Let's start by setting up your company profile
        </Text>

        <Card w="full">
          <CardBody>
            <VStack spacing={6}>
              <FormControl isRequired>
                <FormLabel>Company Name</FormLabel>
                <Input
                  value={formData.name}
                  onChange={(e) => updateFormData('name', e.target.value)}
                  placeholder="Enter your company name"
                />
              </FormControl>

              <FormControl>
                <FormLabel>Industry</FormLabel>
                <Select
                  value={formData.industry}
                  onChange={(e) => updateFormData('industry', e.target.value)}
                >
                  <option value="technology">Technology</option>
                  <option value="healthcare">Healthcare</option>
                  <option value="finance">Finance</option>
                  <option value="education">Education</option>
                  <option value="retail">Retail</option>
                  <option value="manufacturing">Manufacturing</option>
                  <option value="consulting">Consulting</option>
                  <option value="media">Media & Entertainment</option>
                  <option value="other">Other</option>
                </Select>
              </FormControl>
            </VStack>
          </CardBody>
        </Card>

        <HStack justify="space-between" w="full">
          <Button
            onClick={() => router.push('/dashboard')}
            variant="outline"
          >
            Cancel
          </Button>

          <Button
            onClick={submitForm}
            colorScheme="blue"
            isLoading={isLoading}
            loadingText="Creating..."
          >
            Create Company & Continue
          </Button>
        </HStack>
      </VStack>
    </Container>
  )
}