//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qcanframeprocessor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qcanframeprocessor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <optional>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/qcanbusframe.h>
#include <QtSerialBus/qcanframeprocessor.h>
#include <QtSerialBus/private/qcanframeprocessor_p.h>
#include <QtSerialBus/qcanmessagedescription.h>
#include <QtSerialBus/private/qcanmessagedescription_p.h>
#include <QtSerialBus/qcansignaldescription.h>
#include <QtSerialBus/private/qcansignaldescription_p.h>
#include <QtCore/QHash>
#include <QtCore/QMap>
#include <QtCore/QVariant>
#include <QtCore/QtEndian>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 31, as local:qcanframeprocessor.cpp:extractMaxBitNum
static quint16 extractMaxBitNum(quint16 startBit, quint16 bitLength, QSysInfo::Endian endian)
{
#ifdef USE_DBC_COMPATIBLE_BE_HANDLING
    if (endian == QSysInfo::Endian::LittleEndian) {
        return startBit + bitLength - 1;
    } else {
        const auto startByteNum = startBit / 8;
        const auto bitsInStartByte = startBit % 8 + 1;
        const auto leftBits = bitLength - bitsInStartByte;
        if (leftBits <= 0)
            return startBit; // so start bit is the largest

        const auto leftBytesRounded = (leftBits % 8 == 0) ? leftBits / 8 : leftBits / 8 + 1;
        return (startByteNum + leftBytesRounded + 1) * 8 - 1;
    }
#else
    return startBit + bitLength - 1;
#endif // USE_DBC_COMPATIBLE_BE_HANDLING
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 627, as local:qcanframeprocessor.cpp:extractValue
#if defined(USE_DBC_COMPATIBLE_BE_HANDLING)
template <typename T>
static QVariant extractValue(const unsigned char *data, const QCanSignalDescription &signalDesc)
{
    constexpr auto tBitLength = sizeof(T) * 8;
    const auto length = signalDesc.bitLength();
    if constexpr (std::is_floating_point_v<T>)
        Q_ASSERT(tBitLength == length);
    else
        Q_ASSERT(tBitLength >= length);
    const auto maxBytesToRead = (length % 8 == 0) ? length / 8 : length / 8 + 1;
    const auto start = signalDesc.startBit();
    T value = {};
    const bool isBigEndian = signalDesc.dataEndian() == QSysInfo::Endian::BigEndian;
    if (isBigEndian) {
        // Big Endian - start bit is MSB
        if (start % 8 == 7 && length % 8 == 0) {
            // The data is aligned at byte offset, we can simply memcpy
            memcpy(&value, &data[(start - 7) / 8], maxBytesToRead);
        } else {
            // Data is not aligned at byte offset, we need to do some bit
            // shifting. We cannot perform bit operations on float or double
            // types, so we convert the value to uchar *.
            // Because of how BE data is organized, the indices for reading
            // would not be continuous. If we want to extract BE data from the
            // middle 12 bits of a 2-byte payload, we will need to read bits 5-0
            // and 15-10:
            // _________________________________________________________________
            // |7      |6      |5(MSB) |4      |3      |2      |1      |0      |
            // -----------------------------------------------------------------
            // |15     |14     |13     |12     |11     |10(LSB)|9      |8      |
            // -----------------------------------------------------------------
            unsigned char *valueData = reinterpret_cast<unsigned char *>(&value);
            qsizetype bitIdx = start;
            for (qsizetype processedBits = 0; processedBits < length; ++processedBits) {
                const auto dataByteIdx = bitIdx / 8;
                const auto dataBitIdx = bitIdx % 8;
                if (data[dataByteIdx] & (0x01 << dataBitIdx)) {
                    const auto byteIdx = processedBits / 8;
                    // start filling each byte from MSB
                    const auto bitIdx = 7 - (processedBits % 8);
                    valueData[byteIdx] |= (0x01 << bitIdx);
                }
                // handle jump like 0 -> 15 from the example above
                if (bitIdx % 8 == 0)
                    bitIdx += 15;
                else
                    --bitIdx;
            }
        }
    } else {
        // Little Endian - start bit is LSB
        if (start % 8 == 0 && length % 8 == 0) {
            // The data is aligned at byte offset, we can simply memcpy
            memcpy(&value, &data[start / 8], maxBytesToRead);
        } else {
            // Data is not aligned at byte offset, we need to do some bit
            // shifting. We cannot perform bit operations on float or double
            // types, so we convert the value to uchar *.
            unsigned char *valueData = reinterpret_cast<unsigned char *>(&value);
            quint16 valueIdx = 0;
            for (auto i = start; i < start + length; ++i, ++valueIdx) {
                const auto byteIdx = i / 8;
                const auto bitIdx = i % 8;
                if (data[byteIdx] & (0x01 << bitIdx))
                    valueData[valueIdx / 8] |= 0x01 << (valueIdx % 8);
            }
        }
    }
    // check and convert endian
    T convertedValue = {};
    if (isBigEndian)
        convertedValue = qFromBigEndian(value);
    else
        convertedValue = qFromLittleEndian(value);
    const bool endianChanged = convertedValue != value;
    value = convertedValue;
    // for signed & unsigned fill the most significant bits with proper values
    if constexpr (std::is_integral_v<T>) {
        if (tBitLength > length) {
            if (endianChanged) {
                // After endian conversion we have unneeded bits in the end,
                // so we need to cut them
                value = value >> (tBitLength - length);
            }
            // value has more bits than we could actually read, so we need to
            // fill the most significant bits properly
            const auto dataFormat = signalDesc.dataFormat();
            if (dataFormat == QtCanBus::DataFormat::SignedInteger) {
                if (value & (0x01ULL << (length - 1))) {
                    // msb = 1 -> negative value, fill the rest with 1's
                    for (auto i = length; i < tBitLength; ++i)
                        value |= (0x01ULL << i);
                } else {
                    // msb = 0 -> positive value, fill the rest with 0's
                    for (auto i = length; i < tBitLength; ++i)
                        value &= ~(0x01ULL << i);
                }
            } else if (dataFormat == QtCanBus::DataFormat::UnsignedInteger) {
                // simply fill most significant bits with 0's
                for (auto i = length; i < tBitLength; ++i)
                    value &= ~(0x01ULL << i);
            }
        }
    }
    // perform value conversions, if needed
    if (needValueConversion(signalDesc))
        return QVariant::fromValue(convertFromCanValue(value, signalDesc));

    return QVariant::fromValue(value);
}
#endif  // defined(USE_DBC_COMPATIBLE_BE_HANDLING)

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 888, as local:qcanframeprocessor.cpp:encodeValue
#if defined(USE_DBC_COMPATIBLE_BE_HANDLING)
template <typename T>
static void encodeValue(unsigned char *data, const QVariant &valueVar,
                        const QCanSignalDescription &signalDesc)
{
    constexpr auto tBitLength = sizeof(T) * 8;
    const auto length = signalDesc.bitLength();
    if constexpr (std::is_floating_point_v<T>)
        Q_ASSERT(tBitLength == length);
    else
        Q_ASSERT(tBitLength >= length);

    // Perform value conversion.
    T value = {};
    if (needValueConversion(signalDesc))
        value = static_cast<T>(std::round(convertToCanValue(valueVar, signalDesc)));
    else
        value = valueVar.value<T>();

    const bool dataLittleEndian = signalDesc.dataEndian() == QSysInfo::Endian::LittleEndian;

    const auto maxBytesToWrite = (length % 8 == 0) ? length / 8 : length / 8 + 1;

    // always treat the value-to-write as LE for simplicity
    value = qToLittleEndian(value);
    const quint16 start = signalDesc.startBit();
    if (dataLittleEndian) {
        // Little Endian
        if (start % 8 == 0 && length % 8 == 0) {
            // The data is aligned at byte offset, and has a round number of
            // bytes, so we can simply memcpy
            memcpy(&data[start / 8], &value, maxBytesToWrite);
        } else {
            const uchar *valueData = reinterpret_cast<const uchar *>(&value);
            for (quint16 i = 0; i < length; ++i) {
                const auto valueByteIdx = i / 8;
                const auto valueBitIdx = i % 8;
                const auto dataByteIdx = (start + i) / 8;
                const auto dataBitIdx = (start + i) % 8;

                if (valueData[valueByteIdx] & (0x01 << valueBitIdx))
                    data[dataByteIdx] |= (0x01 << dataBitIdx);
                else
                    data[dataByteIdx] &= ~(0x01 << dataBitIdx);
            }
        }
    } else {
        // Big Endian
        if (start % 8 == 7 && length % 8 == 0) {
            // The data is aligned at byte offset and has a round number of
            // bytes, so we can simply memcpy. Just need to convert to BE and
            // take the meaningful bytes (those will be the most significant
            // bytes after switching to BE).
            value = qToBigEndian(value);
            const uchar *valueData = reinterpret_cast<const uchar *>(&value);
            const auto byteIdx = sizeof(value) - maxBytesToWrite;
            memcpy(&data[(start - 7) / 8], &valueData[byteIdx], maxBytesToWrite);
        } else {
            // We need to start from the MSB of the valueToWrite
            // Because of how BE data is organized, the indices for writing
            // would not be continuous. If we want to write BE data to the
            // middle 12 bits of a 2-byte payload, we will need to write bits
            // 5-0 and 15-10:
            // _________________________________________________________________
            // |7      |6      |5(MSB) |4      |3      |2      |1      |0      |
            // -----------------------------------------------------------------
            // |15     |14     |13     |12     |11     |10(LSB)|9      |8      |
            // -----------------------------------------------------------------
            const uchar *valueData = reinterpret_cast<const uchar *>(&value);
            auto dataBit = signalDesc.startBit();
            for (auto valueBit = length - 1; valueBit >= 0; --valueBit) {
                const auto valueByteIdx = valueBit / 8;
                const auto valueBitIdx = valueBit % 8;
                const auto dataByteIdx = dataBit / 8;
                const auto dataBitIdx = dataBit % 8;
                if (valueData[valueByteIdx] & (0x01 << valueBitIdx))
                    data[dataByteIdx] |= (0x01 << dataBitIdx);
                else
                    data[dataByteIdx] &= ~(0x01 << dataBitIdx);
                // handle jumps like 0 -> 15
                if (dataBit % 8 == 0)
                    dataBit += 15;
                else
                    --dataBit;
            }
        }
    }
}
#endif  // defined(USE_DBC_COMPATIBLE_BE_HANDLING)

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 540, as _ZN25QCanFrameProcessorPrivate11resetErrorsEv
inline void QCanFrameProcessorPrivate::resetErrors()
{
    error = QCanFrameProcessor::Error::None;
    errorString.clear();
    warnings.clear();
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 547, as _ZN25QCanFrameProcessorPrivate8setErrorEN18QCanFrameProcessor5ErrorERK7QString
inline void QCanFrameProcessorPrivate::setError(QCanFrameProcessor::Error err, const QString &desc)
{
    error = err;
    errorString = desc;
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 553, as _ZN25QCanFrameProcessorPrivate10addWarningERK7QString
inline void QCanFrameProcessorPrivate::addWarning(const QString &warning)
{
    warnings.push_back(warning);
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 1185, as _ZN25QCanFrameProcessorPrivate3getERK18QCanFrameProcessor
inline QCanFrameProcessorPrivate *QCanFrameProcessorPrivate::get(const QCanFrameProcessor &processor)
{
    return processor.d.get();
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 586, as local:qcanframeprocessor.cpp:needValueConversion
static bool needValueConversion(const QCanSignalDescription &signalDesc)
{
    return !qIsNaN(signalDesc.factor()) || !qIsNaN(signalDesc.offset())
            || !qIsNaN(signalDesc.scaling());
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 592, as local:qcanframeprocessor.cpp:convertFromCanValue
template <typename T>
static double convertFromCanValue(T value, const QCanSignalDescription &signalDesc)
{
    double result = static_cast<double>(value);
    if (!qIsNaN(signalDesc.factor()))
        result *= signalDesc.factor();

    if (!qIsNaN(signalDesc.offset()))
        result += signalDesc.offset();

    if (!qIsNaN(signalDesc.scaling()))
        result *= signalDesc.scaling();

    return result;
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 608, as local:qcanframeprocessor.cpp:convertToCanValue
static double convertToCanValue(const QVariant &value, const QCanSignalDescription &signalDesc)
{
    // Checks for 0 are done in the corresponding setters, so we can divide
    // safely.
    double result = value.toDouble();
    if (!qIsNaN(signalDesc.scaling()))
        result /= signalDesc.scaling();

    if (!qIsNaN(signalDesc.offset()))
        result -= signalDesc.offset();

    if (!qIsNaN(signalDesc.factor()))
        result /= signalDesc.factor();

    return result;
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 740, as local:qcanframeprocessor.cpp:extractValue@740
#if !(defined(USE_DBC_COMPATIBLE_BE_HANDLING))
template <typename T>
static QVariant extractValue(const unsigned char *data, const QCanSignalDescription &signalDesc)
{
    constexpr auto tBitLength = sizeof(T) * 8;
    const auto length = signalDesc.bitLength();
    if constexpr (std::is_floating_point_v<T>)
        Q_ASSERT(tBitLength == length);
    else
        Q_ASSERT(tBitLength >= length);
    const auto maxBytesToRead = (length % 8 == 0) ? length / 8 : length / 8 + 1;
    const auto start = signalDesc.startBit();
    T value = {};
    if (start % 8 == 0 && length % 8 == 0) {
        // The data is aligned at byte offset, we can simply memcpy
        memcpy(&value, &data[start / 8], maxBytesToRead);
    } else {
        // Data is not aligned at byte offset, we need to do some bit shifting
        // We cannot perform bit operations on float or double types, so we
        // convert the value to uchar *.

        // If the data is in big endian, and data length % 8 != 0, then the
        // first byte is not full. So we need to read (8 - length % 8) bits
        // from it, and then complete it properly

        unsigned char *valueData = reinterpret_cast<unsigned char *>(&value);
        quint16 valueIdx = 0;
        quint16 startIdx = start;
        quint16 numToRead = length;
        if (signalDesc.dataEndian() == QSysInfo::Endian::BigEndian) {
            const auto readInFirstByte = length % 8;
            // else we have round number of bytes and all these tricks are not needed
            if (readInFirstByte) {
                const auto missingBits = 8 - readInFirstByte;
                bool lastBitIsOne = false;
                for (auto i = startIdx; i < startIdx + readInFirstByte; ++i, ++valueIdx) {
                    const auto byteIdx = i / 8;
                    const auto bitIdx = i % 8;
                    lastBitIsOne = data[byteIdx] & (0x01 << bitIdx);
                    if (lastBitIsOne)
                        valueData[valueIdx / 8] |= 0x01 << (valueIdx % 8);
                }
                if (lastBitIsOne) {
                    for (auto i = 0; i < missingBits; ++i, ++valueIdx)
                        valueData[valueIdx / 8] |= 0x01 << (valueIdx % 8);
                } else {
                    // We simply have zeros there, but still need to increase valueIdx
                    valueIdx += missingBits;
                }
                startIdx += readInFirstByte;
                numToRead -= readInFirstByte;
            }
        }
        for (auto i = startIdx; i < startIdx + numToRead; ++i, ++valueIdx) {
            const auto byteIdx = i / 8;
            const auto bitIdx = i % 8;
            if (data[byteIdx] & (0x01 << bitIdx))
                valueData[valueIdx / 8] |= 0x01 << (valueIdx % 8);
        }
    }
    // check and convert endian
    T convertedValue = {};
    if (signalDesc.dataEndian() == QSysInfo::Endian::LittleEndian)
        convertedValue = qFromLittleEndian(value);
    else
        convertedValue = qFromBigEndian(value);
    const bool endianChanged = convertedValue != value;
    value = convertedValue;
    // for signed & unsigned fill the most significant bits with proper values
    if constexpr (std::is_integral_v<T>) {
        if (tBitLength > length) {
            if (endianChanged) {
                // After endian conversion we have unneeded bits in the end,
                // so we need to cut them
                value = value >> (tBitLength - maxBytesToRead * 8);
            }
            // value has more bits than we could actually read, so we need to
            // fill the most significant bits properly
            const auto dataFormat = signalDesc.dataFormat();
            if (dataFormat == QtCanBus::DataFormat::SignedInteger) {
                if (value & (0x01ULL << (length - 1))) {
                    // msb = 1 -> negative value, fill the rest with 1's
                    for (auto i = length; i < tBitLength; ++i)
                        value |= (0x01ULL << i);
                } else {
                    // msb = 0 -> positive value, fill the rest with 0's
                    for (auto i = length; i < tBitLength; ++i)
                        value &= ~(0x01ULL << i);
                }
            } else if (dataFormat == QtCanBus::DataFormat::UnsignedInteger) {
                // simply fill most significant bits with 0's
                for (auto i = length; i < tBitLength; ++i)
                    value &= ~(0x01ULL << i);
            }
        }
    }
    // perform value conversions, if needed
    if (needValueConversion(signalDesc))
        return QVariant::fromValue(convertFromCanValue(value, signalDesc));

    return QVariant::fromValue(value);
}
#endif  // !(defined(USE_DBC_COMPATIBLE_BE_HANDLING))

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 844, as local:qcanframeprocessor.cpp:parseAscii
static QVariant parseAscii(const unsigned char *data, const QCanSignalDescription &signalDesc)
{
    Q_ASSERT(signalDesc.bitLength() % 8 == 0);

    const auto length = signalDesc.bitLength();
    const auto start = signalDesc.startBit();

    QByteArray value(length / 8, 0x00);

    char *valueData = value.data();
    quint16 valueIdx = 0;
    for (quint16 i = start; i < start + length; ++i, ++valueIdx) {
        const auto byteIdx = i / 8;
        const auto bitIdx = i % 8;
        if (data[byteIdx] & (0x01 << bitIdx))
            valueData[valueIdx / 8] |= 0x01 << (valueIdx % 8);
    }

    return QVariant(value);
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 978, as local:qcanframeprocessor.cpp:isNativeLittleEndian
#if !(defined(USE_DBC_COMPATIBLE_BE_HANDLING))
static constexpr bool isNativeLittleEndian()
{
#if Q_BYTE_ORDER == Q_LITTLE_ENDIAN
    return true;
#else
    return false;
#endif
}
#endif  // !(defined(USE_DBC_COMPATIBLE_BE_HANDLING))

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 987, as local:qcanframeprocessor.cpp:encodeValue@987
#if !(defined(USE_DBC_COMPATIBLE_BE_HANDLING))
template <typename T>
static void encodeValue(unsigned char *data, const QVariant &valueVar,
                        const QCanSignalDescription &signalDesc)
{
    constexpr auto tBitLength = sizeof(T) * 8;
    const auto length = signalDesc.bitLength();
    if constexpr (std::is_floating_point_v<T>)
        Q_ASSERT(tBitLength == length);
    else
        Q_ASSERT(tBitLength >= length);
    const auto maxBytesToWrite = (length % 8 == 0) ? length / 8 : length / 8 + 1;

    // Perform value conversion.
    T value = {};
    if (needValueConversion(signalDesc))
        value = static_cast<T>(std::round(convertToCanValue(valueVar, signalDesc)));
    else
        value = valueVar.value<T>();

    // Check endian.
    // When doing endian-conversion for values with (bitSize % 8 != 0) we must
    // be very careful, because qTo{Little,Big}Endian swaps whole bytes.
    // After swapping the last byte, which could have less than 8 meaningful
    // bits, becomes the first byte. So we need to adjust it carefully, shifting
    // it in such a way that all meaningless bits are skipped.
    // We also need to consider that we operate on q{u}int64 values for
    // {un}signed integers, so we need to chop the unneeded bytes first.
    const bool dataLittleEndian =
            signalDesc.dataEndian() == QSysInfo::Endian::LittleEndian;

    T valueToWrite = value;
    quint16 writeOffset = 0;
    if (dataLittleEndian && !isNativeLittleEndian()) {
        valueToWrite = qToLittleEndian(valueToWrite);
    } else if (!dataLittleEndian && isNativeLittleEndian()) {
        valueToWrite = qToBigEndian(valueToWrite);
        // for floating point types we always pass the exact type, so no need
        // to shift extra/unneeded bits
        if constexpr (!std::is_floating_point_v<T>) {
            // get rid of the unneeded bytes
            valueToWrite = valueToWrite >> (tBitLength - maxBytesToWrite * 8);
            // skip meaningless bits in the first byte
            writeOffset = maxBytesToWrite * 8 - length;
            if (writeOffset > 0) {
                uchar *valueData = reinterpret_cast<uchar *>(&valueToWrite);
                valueData[0] = valueData[0] << writeOffset;
            }
        }
    }

    const quint16 start = signalDesc.startBit();
    if (start % 8 == 0 && length % 8 == 0) {
        // The data is aligned at byte offset, and has a round number of bytes,
        // so we can simply memcpy
        memcpy(&data[start / 8], &valueToWrite, maxBytesToWrite);
    } else {
        const uchar *valueData = reinterpret_cast<const uchar *>(&valueToWrite);
        for (quint16 i = 0; i < length; ++i) {
            const auto valueByteIdx = (i + writeOffset) / 8;
            const auto valueBitIdx = (i + writeOffset) % 8;
            const auto dataByteIdx = (start + i) / 8;
            const auto dataBitIdx = (start + i) % 8;

            if (valueData[valueByteIdx] & (0x01 << valueBitIdx))
                data[dataByteIdx] |= 0x01 << dataBitIdx;
            else
                data[dataByteIdx] &= ~(0x01 << dataBitIdx);
        }
    }
}
#endif  // !(defined(USE_DBC_COMPATIBLE_BE_HANDLING))

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 1060, as local:qcanframeprocessor.cpp:encodeAscii
static void encodeAscii(unsigned char *data, const QVariant &value,
                        const QCanSignalDescription &signalDesc)
{
    Q_ASSERT(signalDesc.bitLength() % 8 == 0);

    const QByteArray ascii = value.toByteArray();
    // The ascii array can have more or less bytes. Handle it.
    const auto length = std::min(ascii.size() * 8, static_cast<qsizetype>(signalDesc.bitLength()));

    const auto start = signalDesc.startBit();
    for (auto i = 0; i < length; ++i) {
        const auto dataByteIdx = (start + i) / 8;
        const auto dataBitIdx = (start + i) % 8;
        if (ascii.data()[i / 8] & (0x01 << (i % 8)))
            data[dataByteIdx] |= 0x01 << dataBitIdx;
        else
            data[dataByteIdx] &= ~(0x01 << dataBitIdx);
    }
    if (length < signalDesc.bitLength()) {
        // fill the rest of the bits with 0's
        for (auto i = length; i < signalDesc.bitLength(); ++i)
            data[i / 8] &= ~(0x01 << (i % 8));
    }
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 558, as _ZN25QCanFrameProcessorPrivate12decodeSignalERK12QCanBusFrameRK21QCanSignalDescription
inline QVariant QCanFrameProcessorPrivate::decodeSignal(const QCanBusFrame &frame,
                                                 const QCanSignalDescription &signalDesc)
{
    const auto signalDataEnd = extractMaxBitNum(signalDesc.startBit(), signalDesc.bitLength(),
                                                signalDesc.dataEndian());
    const bool dataFromPayload =
            signalDesc.dataSource() == QtCanBus::DataSource::Payload;

    const auto frameIdLength = frame.hasExtendedFrameFormat() ? 29 : 11;
    const auto maxDataLength = dataFromPayload ? frame.payload().size() * 8
                                               : frameIdLength;

    if (signalDataEnd >= maxDataLength) {
        addWarning(QObject::tr("Skipping signal %1 in message with unique id %2. "
                               "Its expected length exceeds the data length.").
                   arg(signalDesc.name(), QString::number(frame.frameId())));
        return QVariant();
    }

    const QByteArray payload = frame.payload();
    const auto frameId = frame.frameId();
    const unsigned char *data = dataFromPayload
            ? reinterpret_cast<const unsigned char *>(payload.data())
            : reinterpret_cast<const unsigned char *>(&frameId);

    return parseData(data, signalDesc);
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 865, as _ZN25QCanFrameProcessorPrivate9parseDataEPKhRK21QCanSignalDescription
inline QVariant QCanFrameProcessorPrivate::parseData(const unsigned char *data,
                                              const QCanSignalDescription &signalDesc)
{
    // We assume that signal's length does not exceed data size.
    // That is checked as a precondition to calling this method, so we do not
    // pass size for the data.
    switch (signalDesc.dataFormat()) {
    case QtCanBus::DataFormat::SignedInteger:
        return extractValue<qint64>(data, signalDesc);
    case QtCanBus::DataFormat::UnsignedInteger:
        return extractValue<quint64>(data, signalDesc);
    case QtCanBus::DataFormat::Float:
        return extractValue<float>(data, signalDesc);
    case QtCanBus::DataFormat::Double:
        return extractValue<double>(data, signalDesc);
    case QtCanBus::DataFormat::AsciiString:
        return parseAscii(data, signalDesc);
    }
    Q_UNREACHABLE();
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 1085, as _ZN25QCanFrameProcessorPrivate12encodeSignalEPhRK8QVariantRK21QCanSignalDescription
inline void QCanFrameProcessorPrivate::encodeSignal(unsigned char *data, const QVariant &value,
                                             const QCanSignalDescription &signalDesc)
{
    // We assume that signal's length does not exceed data size.
    // That is checked as a precondition to calling this method, so we do not
    // pass size for the data.
    switch (signalDesc.dataFormat()) {
    case QtCanBus::DataFormat::SignedInteger:
        encodeValue<qint64>(data, value, signalDesc);
        break;
    case QtCanBus::DataFormat::UnsignedInteger:
        encodeValue<quint64>(data, value, signalDesc);
        break;
    case QtCanBus::DataFormat::Float:
        encodeValue<float>(data, value, signalDesc);
        break;
    case QtCanBus::DataFormat::Double:
        encodeValue<double>(data, value, signalDesc);
        break;
    case QtCanBus::DataFormat::AsciiString:
        encodeAscii(data, value, signalDesc);
        break;
    }
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 1110, as _ZNK25QCanFrameProcessorPrivate15extractUniqueIdERK12QCanBusFrame
inline std::optional<QtCanBus::UniqueId>
QCanFrameProcessorPrivate::extractUniqueId(const QCanBusFrame &frame) const
{
    const auto signalDataEnd = extractMaxBitNum(uidDescription.startBit(),
                                                uidDescription.bitLength(),
                                                uidDescription.endian());
    const bool dataFromPayload = uidDescription.source() == QtCanBus::DataSource::Payload;

    // For the FrameId case we do not really care if the frame id is extended
    // or not, because QCanBusFrame::FrameId is anyway 32-bit unsigned.
    const auto maxDataLength = dataFromPayload ? frame.payload().size() * 8 : 29;

    if (signalDataEnd >= maxDataLength)
        return {}; // add a more specific error description?

    const QByteArray payload = frame.payload();
    const auto frameId = frame.frameId();
    const unsigned char *data = dataFromPayload
            ? reinterpret_cast<const unsigned char *>(payload.data())
            : reinterpret_cast<const unsigned char *>(&frameId);

    // Now we need to do the same as when extracting a value for a signal, but
    // without additional value conversions. We have an extractValue() template
    // function, but it takes a QCanSignalDescription as an input parameter.
    // To reuse the code, we generate a dummy QCanSignalDescription based on the
    // values of uidDescription and call extractValue().
    // This approach introduces some unneeded checks and also result conversions
    // to/from QVariant. If this becomes a problem, we can copy-paste the code
    // from extractValue() and remove the unneeded parts.

    QCanSignalDescription dummyDesc;
    dummyDesc.setDataSource(uidDescription.source());
    dummyDesc.setDataEndian(uidDescription.endian());
    dummyDesc.setStartBit(uidDescription.startBit());
    dummyDesc.setBitLength(uidDescription.bitLength());
    dummyDesc.setDataFormat(QtCanBus::DataFormat::UnsignedInteger);
    // other fields are unused, so default-initialized

    using UnderlyingType = std::underlying_type_t<QtCanBus::UniqueId>;
    const QVariant val = extractValue<UnderlyingType>(data, dummyDesc);
    return QtCanBus::UniqueId{val.value<UnderlyingType>()};
}

//  from ../qtserialbus/src/serialbus/qcanframeprocessor.cpp, line 1153, as _ZN25QCanFrameProcessorPrivate12fillUniqueIdEPhtN8QtCanBus8UniqueIdE
inline bool QCanFrameProcessorPrivate::fillUniqueId(unsigned char *data, quint16 sizeInBits,
                                             QtCanBus::UniqueId uniqueId)
{
    const auto uidDataEnd = extractMaxBitNum(uidDescription.startBit(),
                                             uidDescription.bitLength(),
                                             uidDescription.endian());
    if (uidDataEnd >= sizeInBits) {
        return false; // add a more specific error description?
    }

    // Now we need to do the same as when encoding signal value into the frame,
    // but without additional value conversions. We have encodeValue() template
    // function, but it takes QCanSignalDescription as an input parameter.
    // To reuse the code, we generate a dummy QCanSignalDescription based on the
    // values of uidDescription, and call encodeValue().
    // This approach introduces some unneeded checks and QVariant conversions.
    // If this becomes a problem, we can copy-paste the code from encodeValue()
    // and remove all the unneeded parts.

    QCanSignalDescription dummyDesc;
    dummyDesc.setDataSource(uidDescription.source());
    dummyDesc.setDataEndian(uidDescription.endian());
    dummyDesc.setStartBit(uidDescription.startBit());
    dummyDesc.setBitLength(uidDescription.bitLength());
    dummyDesc.setDataFormat(QtCanBus::DataFormat::UnsignedInteger);
    // other fields are unused, so default-initialized

    using UnderlyingType = std::underlying_type_t<QtCanBus::UniqueId>;
    encodeValue<UnderlyingType>(data, QVariant::fromValue(qToUnderlying(uniqueId)), dummyDesc);
    return true;
}
//  -----------------------------------------------------------------------

//  void QCanFrameProcessorPrivate::resetErrors()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCanFrameProcessorPrivate11resetErrorsEv(
    QCanFrameProcessorPrivate *self) {
  self->resetErrors();
}

//  void QCanFrameProcessorPrivate::setError(QCanFrameProcessor::Error err,
//      const QString &desc)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCanFrameProcessorPrivate8setErrorEN18QCanFrameProcessor5ErrorERK7QString(
    QCanFrameProcessorPrivate *self,
    QCanFrameProcessor::Error err,
    const QString *desc) {
  self->setError(err, *desc);
}

//  void QCanFrameProcessorPrivate::addWarning(const QString &warning)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCanFrameProcessorPrivate10addWarningERK7QString(
    QCanFrameProcessorPrivate *self,
    const QString *warning) {
  self->addWarning(*warning);
}

//  QCanFrameProcessorPrivate *QCanFrameProcessorPrivate::get(const
//      QCanFrameProcessor &processor)
extern "C" Q_DECL_EXPORT
QCanFrameProcessorPrivate *ritual_ZN25QCanFrameProcessorPrivate3getERK18QCanFrameProcessor(
    const QCanFrameProcessor *processor) {
  return QCanFrameProcessorPrivate::get(*processor);
}

//  QCanFrameProcessorPrivate::~QCanFrameProcessorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCanFrameProcessorPrivateD1Ev(
    QCanFrameProcessorPrivate *self) {
  delete self;
}

//  a std::optional<QtCanBus::UniqueId> a ritual of QCanFrameProcessorPrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCanFrameProcessorPrivate__std_optional_QtCanBus_UniqueId(
    std::optional<QtCanBus::UniqueId> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtSerialBus/qcanuniqueiddescription.h>
#include <QtCore/qlist.h>

//  QCanFrameProcessorPrivate::QCanFrameProcessorPrivate()
extern "C" Q_DECL_EXPORT
QCanFrameProcessorPrivate *ritual_ZN25QCanFrameProcessorPrivateC1Ev() {
  return new QCanFrameProcessorPrivate();
}

//  QCanFrameProcessorPrivate::QCanFrameProcessorPrivate(const
//      QCanFrameProcessorPrivate &other)
extern "C" Q_DECL_EXPORT
QCanFrameProcessorPrivate *ritual_ZN25QCanFrameProcessorPrivateC1ERKS_(
    const QCanFrameProcessorPrivate *other) {
  return new QCanFrameProcessorPrivate(*other);
}

//  reads the data member QCanFrameProcessor::Error
//      QCanFrameProcessorPrivate::error
extern "C" Q_DECL_EXPORT
QCanFrameProcessor::Error ritual_get_25QCanFrameProcessorPrivate5error(
    QCanFrameProcessorPrivate *self) {
  return self->error;
}

//  writes the data member QCanFrameProcessor::Error
//      QCanFrameProcessorPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanFrameProcessorPrivate5error(
    QCanFrameProcessorPrivate *self,
    QCanFrameProcessor::Error value) {
  self->error = value;
}

//  reads the data member QString QCanFrameProcessorPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QCanFrameProcessorPrivate11errorString(
    QCanFrameProcessorPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QCanFrameProcessorPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanFrameProcessorPrivate11errorString(
    QCanFrameProcessorPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QStringList QCanFrameProcessorPrivate::warnings
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_25QCanFrameProcessorPrivate8warnings(
    QCanFrameProcessorPrivate *self) {
  return &self->warnings;
}

//  writes the data member QStringList QCanFrameProcessorPrivate::warnings
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanFrameProcessorPrivate8warnings(
    QCanFrameProcessorPrivate *self,
    const QList<QString> *value) {
  self->warnings = *value;
}

//  reads the data member QCanUniqueIdDescription
//      QCanFrameProcessorPrivate::uidDescription
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescription *ritual_get_25QCanFrameProcessorPrivate14uidDescription(
    QCanFrameProcessorPrivate *self) {
  return &self->uidDescription;
}

//  writes the data member QCanUniqueIdDescription
//      QCanFrameProcessorPrivate::uidDescription
extern "C" Q_DECL_EXPORT
void ritual_set_25QCanFrameProcessorPrivate14uidDescription(
    QCanFrameProcessorPrivate *self,
    const QCanUniqueIdDescription *value) {
  self->uidDescription = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qvariant.h>

//  QVariant QCanFrameProcessorPrivate::decodeSignal(const QCanBusFrame
//      &frame, const QCanSignalDescription &signalDesc)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN25QCanFrameProcessorPrivate12decodeSignalERK12QCanBusFrameRK21QCanSignalDescription(
    QCanFrameProcessorPrivate *self,
    const QCanBusFrame *frame,
    const QCanSignalDescription *signalDesc) {
  return new QVariant(self->decodeSignal(*frame, *signalDesc));
}

//  QVariant QCanFrameProcessorPrivate::parseData(const unsigned char *data,
//      const QCanSignalDescription &signalDesc)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN25QCanFrameProcessorPrivate9parseDataEPKhRK21QCanSignalDescription(
    QCanFrameProcessorPrivate *self,
    const unsigned char *data,
    const QCanSignalDescription *signalDesc) {
  return new QVariant(self->parseData(data, *signalDesc));
}

//  void QCanFrameProcessorPrivate::encodeSignal(unsigned char *data, const
//      QVariant &value, const QCanSignalDescription &signalDesc)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCanFrameProcessorPrivate12encodeSignalEPhRK8QVariantRK21QCanSignalDescription(
    QCanFrameProcessorPrivate *self,
    unsigned char *data,
    const QVariant *value,
    const QCanSignalDescription *signalDesc) {
  self->encodeSignal(data, *value, *signalDesc);
}

//  std::optional<QtCanBus::UniqueId>
//      QCanFrameProcessorPrivate::extractUniqueId(const QCanBusFrame &frame)
//      const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK25QCanFrameProcessorPrivate15extractUniqueIdERK12QCanBusFrame(
    const QCanFrameProcessorPrivate *self,
    const QCanBusFrame *frame) {
  static thread_local long long held;
  return [](const std::optional<QtCanBus::UniqueId> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->extractUniqueId(
          *frame));
}

//  bool QCanFrameProcessorPrivate::fillUniqueId(unsigned char *data, quint16
//      sizeInBits, QtCanBus::UniqueId uniqueId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QCanFrameProcessorPrivate12fillUniqueIdEPhtN8QtCanBus8UniqueIdE(
    QCanFrameProcessorPrivate *self,
    unsigned char *data,
    quint16 sizeInBits,
    QtCanBus::UniqueId uniqueId) {
  return self->fillUniqueId(data, sizeInBits, uniqueId);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanFrameProcessorPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanFrameProcessorPrivate() {
  return new QMetaType(QMetaType::fromType<QCanFrameProcessorPrivate>());
}
