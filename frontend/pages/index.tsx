import {
  Box,
  Button,
  Container,
  Heading,
  Text,
  VStack,
  HStack,
  Icon,
  useColorModeValue,
  SimpleGrid,
  Card,
  CardBody,
  Badge,
  Stack,
  Flex,
  Divider,
} from '@chakra-ui/react'
import {
  FaRocket,
  FaBrain,
  FaChartLine,
  FaUsers,
  FaLightbulb,
  FaSync,
  FaTwitter,
  FaLinkedin,
  FaFacebook,
  FaCheckCircle
} from 'react-icons/fa'
import Link from 'next/link'

export default function Home() {
  const bgColor = useColorModeValue('white', 'gray.900')
  const cardBg = useColorModeValue('white', 'gray.800')
  const sectionBg = useColorModeValue('cream.50', 'gray.800')

  return (
    <Box minH="100vh" bg={bgColor}>
      {/* Hero Section */}
      <Container maxW="container.xl" py={20}>
        <VStack spacing={8} align="center">
          <VStack spacing={6} textAlign="center" maxW="900px">
            <Badge colorScheme="purple" bg="purple.200" color="purple.900" fontSize="sm" px={4} py={2} borderRadius="full">
              AI-Powered Marketing Platform
            </Badge>
            <Heading
              fontSize={{ base: '5xl', md: '7xl' }}
              fontWeight="bold"
              bgGradient="linear(to-r, brand.500, purple.400, lavender.200)"
              bgClip="text"
              lineHeight="shorter"
            >
              BrandWise
            </Heading>
            <Text fontSize={{ base: 'xl', md: '2xl' }} color="gray.600" maxW="700px" lineHeight="tall">
              Transform your marketing with AI that understands your brand. Create compelling,
              consistent content across all platforms in minutes, not hours.
            </Text>
            <HStack spacing={4} pt={4}>
              <Link href="/auth/register">
                <Button
                  bg="brand.500"
                  color="white"
                  size="lg"
                  leftIcon={<FaRocket />}
                  px={8}
                  py={6}
                  fontSize="lg"
                  _hover={{ bg: 'brand.600' }}
                  borderRadius="full"
                >
                  Start Creating Content
                </Button>
              </Link>
              <Link href="/auth/login">
                <Button
                  variant="outline"
                  borderColor="brand.500"
                  color="brand.500"
                  size="lg"
                  px={8}
                  py={6}
                  fontSize="lg"
                  borderRadius="full"
                  _hover={{ bg: 'cream.50' }}
                >
                  Sign In
                </Button>
              </Link>
            </HStack>
            <Text fontSize="sm" color="gray.500">
              No credit card required • Free to start
            </Text>
          </VStack>
        </VStack>
      </Container>

      {/* Value Proposition */}
      <Box bg={sectionBg} py={16}>
        <Container maxW="container.xl">
          <VStack spacing={12}>
            <VStack spacing={4} textAlign="center">
              <Heading size="lg" color="brand.700">
                Why Marketing Teams Choose BrandWise
              </Heading>
              <Text fontSize="lg" color="gray.600" maxW="600px">
                Stop struggling with inconsistent messaging and time-consuming content creation
              </Text>
            </VStack>

            <SimpleGrid columns={{ base: 1, md: 3 }} spacing={8} w="full">
              <Card bg={cardBg} shadow="xl" borderTop="4px solid" borderTopColor="brand.500" borderRadius="xl">
                <CardBody>
                  <VStack spacing={4} align="start">
                    <Icon as={FaBrain} boxSize={10} color="brand.500" />
                    <Heading size="md">Intelligent Content Creation</Heading>
                    <Text color="gray.600">
                      Our AI analyzes your goals and recommends the perfect content style,
                      then generates high-quality copy that converts.
                    </Text>
                    <HStack spacing={2} pt={2}>
                      <Icon as={FaCheckCircle} color="purple.400" />
                      <Text fontSize="sm" color="gray.500">Goal-driven content strategy</Text>
                    </HStack>
                  </VStack>
                </CardBody>
              </Card>

              <Card bg={cardBg} shadow="xl" borderTop="4px solid" borderTopColor="purple.400" borderRadius="xl">
                <CardBody>
                  <VStack spacing={4} align="start">
                    <Icon as={FaUsers} boxSize={10} color="purple.400" />
                    <Heading size="md">Brand Consistency Guaranteed</Heading>
                    <Text color="gray.600">
                      Train your personal AI assistant with your brand voice, messaging,
                      and guidelines. Never worry about off-brand content again.
                    </Text>
                    <HStack spacing={2} pt={2}>
                      <Icon as={FaCheckCircle} color="lavender.400" />
                      <Text fontSize="sm" color="gray.500">Always on-brand messaging</Text>
                    </HStack>
                  </VStack>
                </CardBody>
              </Card>

              <Card bg={cardBg} shadow="xl" borderTop="4px solid" borderTopColor="lavender.400" borderRadius="xl">
                <CardBody>
                  <VStack spacing={4} align="start">
                    <Icon as={FaSync} boxSize={10} color="lavender.400" />
                    <Heading size="md">Multi-Platform Optimization</Heading>
                    <Text color="gray.600">
                      Generate content optimized for each platform's unique audience
                      and best practices. One input, multiple perfect outputs.
                    </Text>
                    <HStack spacing={2} pt={2}>
                      <Icon as={FaCheckCircle} color="purple.500" />
                      <Text fontSize="sm" color="gray.500">Platform-specific optimization</Text>
                    </HStack>
                  </VStack>
                </CardBody>
              </Card>
            </SimpleGrid>
          </VStack>
        </Container>
      </Box>

      {/* Platform Support */}
      <Container maxW="container.xl" py={16}>
        <VStack spacing={8}>
          <VStack spacing={4} textAlign="center">
            <Heading size="lg" color="brand.700">Optimized for Every Platform</Heading>
            <Text fontSize="lg" color="gray.600">
              Create content that performs on the platforms that matter to your business
            </Text>
          </VStack>
          <HStack spacing={12} justify="center">
            <VStack spacing={3}>
              <Box bg="white" p={4} borderRadius="full" shadow="lg" border="3px solid" borderColor="purple.200">
                <Icon as={FaTwitter} boxSize={12} color="twitter.500" />
              </Box>
              <Text fontWeight="medium" color="brand.600">Twitter</Text>
            </VStack>
            <VStack spacing={3}>
              <Box bg="white" p={4} borderRadius="full" shadow="lg" border="3px solid" borderColor="lavender.200">
                <Icon as={FaLinkedin} boxSize={12} color="linkedin.500" />
              </Box>
              <Text fontWeight="medium" color="brand.600">LinkedIn</Text>
            </VStack>
            <VStack spacing={3}>
              <Box bg="white" p={4} borderRadius="full" shadow="lg" border="3px solid" borderColor="purple.300">
                <Icon as={FaFacebook} boxSize={12} color="facebook.500" />
              </Box>
              <Text fontWeight="medium" color="brand.600">Facebook</Text>
            </VStack>
          </HStack>
        </VStack>
      </Container>

      {/* How It Works */}
      <Container maxW="container.xl" py={16}>
        <VStack spacing={12}>
          <VStack spacing={4} textAlign="center">
            <Heading size="lg" color="brand.700">How BrandWise Works</Heading>
            <Text fontSize="lg" color="gray.600" maxW="600px">
              From brand setup to content creation in three simple steps
            </Text>
          </VStack>

          <SimpleGrid columns={{ base: 1, md: 3 }} spacing={8} w="full">
            <VStack spacing={4} textAlign="center">
              <Box position="relative">
                <Icon as={FaLightbulb} boxSize={16} color="lavender.400" />
                <Badge
                  position="absolute"
                  top="-2"
                  right="-2"
                  bg="brand.500"
                  color="white"
                  borderRadius="full"
                  px={2}
                >
                  1
                </Badge>
              </Box>
              <Heading size="md" color="brand.600">Setup Your Brand</Heading>
              <Text color="gray.600">
                Complete our brand onboarding to train your AI assistant with your
                voice, audience, and messaging guidelines.
              </Text>
            </VStack>

            <VStack spacing={4} textAlign="center">
              <Box position="relative">
                <Icon as={FaBrain} boxSize={16} color="purple.400" />
                <Badge
                  position="absolute"
                  top="-2"
                  right="-2"
                  bg="brand.500"
                  color="white"
                  borderRadius="full"
                  px={2}
                >
                  2
                </Badge>
              </Box>
              <Heading size="md" color="brand.600">Describe Your Goal</Heading>
              <Text color="gray.600">
                Tell us what you want to achieve. Our AI analyzes your goal and
                recommends the best content approach.
              </Text>
            </VStack>

            <VStack spacing={4} textAlign="center">
              <Box position="relative">
                <Icon as={FaRocket} boxSize={16} color="brand.500" />
                <Badge
                  position="absolute"
                  top="-2"
                  right="-2"
                  bg="brand.500"
                  color="white"
                  borderRadius="full"
                  px={2}
                >
                  3
                </Badge>
              </Box>
              <Heading size="md" color="brand.600">Get Perfect Content</Heading>
              <Text color="gray.600">
                Receive high-quality, on-brand content optimized for each platform.
                Ready to publish or refine further.
              </Text>
            </VStack>
          </SimpleGrid>
        </VStack>
      </Container>

      {/* CTA Section */}
      <Box bg="brand.500" py={20}>
        <Container maxW="container.xl">
          <VStack spacing={8} textAlign="center">
            <Heading
              size="xl"
              color="white"
              maxW="600px"
            >
              Ready to Transform Your Content Marketing?
            </Heading>
            <Text
              fontSize="xl"
              color="cream.100"
              maxW="500px"
            >
              Join forward-thinking marketers who trust BrandWise to create
              consistent, compelling content at scale.
            </Text>
            <Link href="/auth/register">
              <Button
                bg="white"
                color="brand.500"
                size="lg"
                leftIcon={<FaRocket />}
                px={12}
                py={6}
                fontSize="lg"
                borderRadius="full"
                _hover={{ bg: 'cream.50' }}
                fontWeight="bold"
              >
                Start Your Free Trial
              </Button>
            </Link>
            <Text
              fontSize="sm"
              color="cream.200"
            >
              No setup fees • Cancel anytime • 14-day free trial
            </Text>
          </VStack>
        </Container>
      </Box>
    </Box>
  )
}