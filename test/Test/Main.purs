module Test.Main where

import Prelude

import Data.Either (Either(..))
import Effect (Effect)
import Effect.Exception (catchException, error, message, throw, throwException, try)
import Test.Assert (assert, assertEqual)

main :: Effect Unit
main = do
  let e = error "boom"
  assertEqual { actual: message e, expected: "boom" }

  res1 <- try (throw "failed" :: Effect Int)
  case res1 of
    Left err -> assertEqual { actual: message err, expected: "failed" }
    Right _ -> assert false

  res2 <- try (pure 42 :: Effect Int)
  case res2 of
    Right v -> assertEqual { actual: v, expected: 42 }
    Left _ -> assert false

  msg <- catchException (pure <<< message) (throwException (error "caught") $> "ok")
  assertEqual { actual: msg, expected: "caught" }
