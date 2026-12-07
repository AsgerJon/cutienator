//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/6.12.0/QtGrpc/private/qgrpccommonoptions_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtGrpc/QtGrpc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/private/qgrpccommonoptions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/qtgrpcnamespace.h>
#include <QtCore/qbytearrayview.h>
#include <optional>
#include <chrono>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGrpc/private/qgrpccommonoptions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 10, as _ZN13QtGrpcPrivate6toHashERK10QMultiHashI10QByteArrayS1_E
#if QT_DEPRECATED_SINCE(6, 13)
inline QHash<QByteArray, QByteArray>
QtGrpcPrivate::toHash(const QMultiHash<QByteArray, QByteArray> &multiHash)
{
    // Transform a QMultiHash into a QHash by keeping only the first value for each key.
    // The first value will be the newest one when iterating the multi-hash.
    QHash<QByteArray, QByteArray> out;
    out.reserve(multiHash.size());
    for (const auto &[k, v] : multiHash.asKeyValueRange())
        out.try_emplace(k, v);
    return out;
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 74, as _ZNK18QGrpcCommonOptions15deadlineTimeoutEv
inline std::optional<std::chrono::milliseconds> QGrpcCommonOptions::deadlineTimeout() const noexcept
{
    return m_timeout;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 92, as _ZN18QGrpcCommonOptions18setDeadlineTimeoutENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE
inline void QGrpcCommonOptions::setDeadlineTimeout(std::chrono::milliseconds t)
{
    m_timeout = t;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 30, as _ZNKR18QGrpcCommonOptions8metadataEv
#if QT_DEPRECATED_SINCE(6, 13)
inline const QHash<QByteArray, QByteArray> &QGrpcCommonOptions::metadata() const & noexcept
{
    return m_deprecatedMetadata;
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 54, as _ZN18QGrpcCommonOptions11setMetadataERK5QHashI10QByteArrayS1_E
#if QT_DEPRECATED_SINCE(6, 13)
inline void QGrpcCommonOptions::setMetadata(const QHash<QByteArray, QByteArray> &md)
{
    m_deprecatedMetadata = md;
    m_metadata = QMultiHash<QByteArray, QByteArray>(md);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 59, as _ZN18QGrpcCommonOptions11setMetadataEO5QHashI10QByteArrayS1_E
#if QT_DEPRECATED_SINCE(6, 13)
inline void QGrpcCommonOptions::setMetadata(QHash<QByteArray, QByteArray> &&md)
{
    m_deprecatedMetadata = std::move(md);
    m_metadata = QMultiHash<QByteArray, QByteArray>(m_deprecatedMetadata);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 107, as _ZNKR18QGrpcCommonOptions8metadataEN6QtGrpc12MultiValue_tE
inline const QMultiHash<QByteArray, QByteArray> &
QGrpcCommonOptions::metadata(QtGrpc::MultiValue_t /*tag*/) const & noexcept
{
    return m_metadata;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 123, as _ZN18QGrpcCommonOptions11setMetadataERK10QMultiHashI10QByteArrayS1_E
inline void QGrpcCommonOptions::setMetadata(const QMultiHash<QByteArray, QByteArray> &md)
{
    m_metadata = md;
#if QT_DEPRECATED_SINCE(6, 13)
    m_deprecatedMetadata = QtGrpcPrivate::toHash(m_metadata);
#endif
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 131, as _ZN18QGrpcCommonOptions11setMetadataEO10QMultiHashI10QByteArrayS1_E
inline void QGrpcCommonOptions::setMetadata(QMultiHash<QByteArray, QByteArray> &&md)
{
    m_metadata = std::move(md);
#if QT_DEPRECATED_SINCE(6, 13)
    m_deprecatedMetadata = QtGrpcPrivate::toHash(m_metadata);
#endif
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 152, as _ZN18QGrpcCommonOptions11addMetadataEO10QByteArrayS1_
inline void QGrpcCommonOptions::addMetadata(QByteArray &&key, QByteArray &&value)
{
#if QT_DEPRECATED_SINCE(6, 13)
    m_deprecatedMetadata.insertOrAssign(key, value);
#endif
    m_metadata.emplace(std::move(key), std::move(value));
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 160, as _ZNK18QGrpcCommonOptions16containsMetadataE14QByteArrayViewS0_
inline bool QGrpcCommonOptions::containsMetadata(QByteArrayView key, QByteArrayView value) const
{
    const auto &md = metadata(QtGrpc::MultiValue);
    auto [f, l] = md.equal_range(key);
    return std::find(f, l, value) != l;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 179, as _ZNK18QGrpcCommonOptions20filterServerMetadataEv
inline std::optional<bool> QGrpcCommonOptions::filterServerMetadata() const noexcept
{
    return m_filterServerMetadata;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 195, as _ZN18QGrpcCommonOptions23setFilterServerMetadataEb
inline void QGrpcCommonOptions::setFilterServerMetadata(bool value)
{
    m_filterServerMetadata = value;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 217, as _ZNK18QGrpcCommonOptions25maximumReceiveMessageSizeEv
inline std::optional<quint64> QGrpcCommonOptions::maximumReceiveMessageSize() const noexcept
{
    return m_maximumReceiveMessageSize;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 243, as _ZN18QGrpcCommonOptions28setMaximumReceiveMessageSizeEy
inline void QGrpcCommonOptions::setMaximumReceiveMessageSize(quint64 size)
{
    m_maximumReceiveMessageSize = size;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 260, as _ZNK18QGrpcCommonOptions18requestCompressionEv
inline std::optional<QtGrpc::CompressionAlgorithm> QGrpcCommonOptions::requestCompression() const noexcept
{
    return m_requestCompression;
}

//  from ../qtgrpc/src/grpc/qgrpccommonoptions.cpp, line 286, as _ZN18QGrpcCommonOptions21setRequestCompressionEN6QtGrpc20CompressionAlgorithmE
inline void QGrpcCommonOptions::setRequestCompression(QtGrpc::CompressionAlgorithm algorithm)
{
    m_requestCompression = algorithm;
}
//  -----------------------------------------------------------------------

//  QGrpcCommonOptions::QGrpcCommonOptions()
extern "C" Q_DECL_EXPORT
QGrpcCommonOptions *ritual_ZN18QGrpcCommonOptionsC1Ev() {
  return new QGrpcCommonOptions();
}

//  QGrpcCommonOptions::~QGrpcCommonOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptionsD1Ev(QGrpcCommonOptions *self) {
  delete self;
}

//  std::optional<std::chrono::milliseconds>
//      QGrpcCommonOptions::deadlineTimeout() const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK18QGrpcCommonOptions15deadlineTimeoutEv(
    const QGrpcCommonOptions *self) {
  static thread_local long long held;
  return [](const std::optional<std::chrono::milliseconds> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(given->count());
    return &held;
  }(
      self->deadlineTimeout());
}

//  void QGrpcCommonOptions::setDeadlineTimeout(std::chrono::milliseconds t)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions18setDeadlineTimeoutENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE(
    QGrpcCommonOptions *self,
    long long t) {
  self->setDeadlineTimeout(std::chrono::milliseconds(t));
}

#if QT_DEPRECATED_SINCE(6, 13)
//  const QHash<QByteArray, QByteArray> &QGrpcCommonOptions::metadata() const
extern "C" Q_DECL_EXPORT
const QHash<QByteArray, QByteArray> *ritual_ZNKR18QGrpcCommonOptions8metadataEv(
    const QGrpcCommonOptions *self) {
  return &(self->metadata());
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QGrpcCommonOptions::setMetadata(const QHash<QByteArray, QByteArray>
//      &md)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions11setMetadataERK5QHashI10QByteArrayS1_E(
    QGrpcCommonOptions *self,
    const QHash<QByteArray, QByteArray> *md) {
  self->setMetadata(*md);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QGrpcCommonOptions::setMetadata(QHash<QByteArray, QByteArray> &&md)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions11setMetadataEO5QHashI10QByteArrayS1_E(
    QGrpcCommonOptions *self,
    QHash<QByteArray, QByteArray> *md) {
  self->setMetadata(std::move(*md));
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  const QMultiHash<QByteArray, QByteArray>
//      &QGrpcCommonOptions::metadata(QtGrpc::MultiValue_t a0) const
extern "C" Q_DECL_EXPORT
const QMultiHash<QByteArray, QByteArray> *ritual_ZNKR18QGrpcCommonOptions8metadataEN6QtGrpc12MultiValue_tE(
    const QGrpcCommonOptions *self,
    const QtGrpc::MultiValue_t *a0) {
  return &(self->metadata(*a0));
}

#if QT_DEPRECATED_SINCE(6, 13)
//  void QGrpcCommonOptions::setMetadata(const QMultiHash<QByteArray,
//      QByteArray> &md)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions11setMetadataERK10QMultiHashI10QByteArrayS1_E(
    QGrpcCommonOptions *self,
    const QMultiHash<QByteArray, QByteArray> *md) {
  self->setMetadata(*md);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QGrpcCommonOptions::setMetadata(QMultiHash<QByteArray, QByteArray>
//      &&md)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions11setMetadataEO10QMultiHashI10QByteArrayS1_E(
    QGrpcCommonOptions *self,
    QMultiHash<QByteArray, QByteArray> *md) {
  self->setMetadata(std::move(*md));
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  void QGrpcCommonOptions::addMetadata(QByteArray &&key, QByteArray
//      &&value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions11addMetadataEO10QByteArrayS1_(
    QGrpcCommonOptions *self,
    QByteArray *key,
    QByteArray *value) {
  self->addMetadata(std::move(*key), std::move(*value));
}

//  bool QGrpcCommonOptions::containsMetadata(QByteArrayView key,
//      QByteArrayView value) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QGrpcCommonOptions16containsMetadataE14QByteArrayViewS0_(
    const QGrpcCommonOptions *self,
    const QByteArrayView *key,
    const QByteArrayView *value) {
  return self->containsMetadata(*key, *value);
}

//  std::optional<bool> QGrpcCommonOptions::filterServerMetadata() const
extern "C" Q_DECL_EXPORT
bool *ritual_ZNK18QGrpcCommonOptions20filterServerMetadataEv(
    const QGrpcCommonOptions *self) {
  static thread_local bool held;
  return [](const std::optional<bool> &given) -> bool * {
    if (!given) return nullptr;
    held = static_cast<bool>(*given);
    return &held;
  }(
      self->filterServerMetadata());
}

//  void QGrpcCommonOptions::setFilterServerMetadata(bool value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions23setFilterServerMetadataEb(
    QGrpcCommonOptions *self,
    bool value) {
  self->setFilterServerMetadata(value);
}

//  std::optional<quint64> QGrpcCommonOptions::maximumReceiveMessageSize()
//      const
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_ZNK18QGrpcCommonOptions25maximumReceiveMessageSizeEv(
    const QGrpcCommonOptions *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint64> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(
      self->maximumReceiveMessageSize());
}

//  void QGrpcCommonOptions::setMaximumReceiveMessageSize(quint64 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions28setMaximumReceiveMessageSizeEy(
    QGrpcCommonOptions *self,
    quint64 size) {
  self->setMaximumReceiveMessageSize(size);
}

//  std::optional<QtGrpc::CompressionAlgorithm>
//      QGrpcCommonOptions::requestCompression() const
extern "C" Q_DECL_EXPORT
long long *ritual_ZNK18QGrpcCommonOptions18requestCompressionEv(
    const QGrpcCommonOptions *self) {
  static thread_local long long held;
  return [](const std::optional<QtGrpc::CompressionAlgorithm> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(
      self->requestCompression());
}

//  void
//      QGrpcCommonOptions::setRequestCompression(QtGrpc::CompressionAlgorith
//      m algorithm)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGrpcCommonOptions21setRequestCompressionEN6QtGrpc20CompressionAlgorithmE(
    QGrpcCommonOptions *self,
    QtGrpc::CompressionAlgorithm algorithm) {
  self->setRequestCompression(algorithm);
}

//  a std::optional<std::chrono::milliseconds> a ritual of QGrpcCommonOptions
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGrpcCommonOptions__std_optional_std_chrono_milliseconds(
    std::optional<std::chrono::milliseconds> *self) {
  delete self;
}

//  a std::optional<bool> a ritual of QGrpcCommonOptions gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGrpcCommonOptions__std_optional_bool(
    std::optional<bool> *self) {
  delete self;
}

//  a std::optional<quint64> a ritual of QGrpcCommonOptions gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGrpcCommonOptions__std_optional_quint64(
    std::optional<quint64> *self) {
  delete self;
}

//  a std::optional<QtGrpc::CompressionAlgorithm> a ritual of
//      QGrpcCommonOptions gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGrpcCommonOptions__std_optional_QtGrpc_CompressionAlgorithm(
    std::optional<QtGrpc::CompressionAlgorithm> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGrpcCommonOptions::QGrpcCommonOptions(const QGrpcCommonOptions &other)
extern "C" Q_DECL_EXPORT
QGrpcCommonOptions *ritual_ZN18QGrpcCommonOptionsC1ERKS_(
    const QGrpcCommonOptions *other) {
  return new QGrpcCommonOptions(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member std::optional<std::chrono::milliseconds>
//      QGrpcCommonOptions::m_timeout
extern "C" Q_DECL_EXPORT
long long *ritual_get_18QGrpcCommonOptions9m_timeout(
    QGrpcCommonOptions *self) {
  static thread_local long long held;
  return [](const std::optional<std::chrono::milliseconds> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(given->count());
    return &held;
  }(self->m_timeout);
}

//  writes the data member std::optional<std::chrono::milliseconds>
//      QGrpcCommonOptions::m_timeout
extern "C" Q_DECL_EXPORT
void ritual_set_18QGrpcCommonOptions9m_timeout(
    QGrpcCommonOptions *self,
    const long long *value) {
  self->m_timeout = value ? std::optional<std::chrono::milliseconds>(std::chrono::milliseconds(*value)) : std::optional<std::chrono::milliseconds>();
}

//  reads the data member QMultiHash<QByteArray, QByteArray>
//      QGrpcCommonOptions::m_metadata
extern "C" Q_DECL_EXPORT
QMultiHash<QByteArray, QByteArray> *ritual_get_18QGrpcCommonOptions10m_metadata(
    QGrpcCommonOptions *self) {
  return &self->m_metadata;
}

//  writes the data member QMultiHash<QByteArray, QByteArray>
//      QGrpcCommonOptions::m_metadata
extern "C" Q_DECL_EXPORT
void ritual_set_18QGrpcCommonOptions10m_metadata(
    QGrpcCommonOptions *self,
    const QMultiHash<QByteArray, QByteArray> *value) {
  self->m_metadata = *value;
}

#if QT_DEPRECATED_SINCE(6, 13)
//  reads the data member QHash<QByteArray, QByteArray>
//      QGrpcCommonOptions::m_deprecatedMetadata
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QByteArray> *ritual_get_18QGrpcCommonOptions20m_deprecatedMetadata(
    QGrpcCommonOptions *self) {
  return &self->m_deprecatedMetadata;
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  writes the data member QHash<QByteArray, QByteArray>
//      QGrpcCommonOptions::m_deprecatedMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_18QGrpcCommonOptions20m_deprecatedMetadata(
    QGrpcCommonOptions *self,
    const QHash<QByteArray, QByteArray> *value) {
  self->m_deprecatedMetadata = *value;
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  reads the data member std::optional<bool>
//      QGrpcCommonOptions::m_filterServerMetadata
extern "C" Q_DECL_EXPORT
bool *ritual_get_18QGrpcCommonOptions22m_filterServerMetadata(
    QGrpcCommonOptions *self) {
  static thread_local bool held;
  return [](const std::optional<bool> &given) -> bool * {
    if (!given) return nullptr;
    held = static_cast<bool>(*given);
    return &held;
  }(self->m_filterServerMetadata);
}

//  writes the data member std::optional<bool>
//      QGrpcCommonOptions::m_filterServerMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_18QGrpcCommonOptions22m_filterServerMetadata(
    QGrpcCommonOptions *self,
    const bool *value) {
  self->m_filterServerMetadata = value ? std::optional<bool>(static_cast<bool>(*value)) : std::optional<bool>();
}

//  reads the data member std::optional<quint64>
//      QGrpcCommonOptions::m_maximumReceiveMessageSize
extern "C" Q_DECL_EXPORT
unsigned long long *ritual_get_18QGrpcCommonOptions27m_maximumReceiveMessageSize(
    QGrpcCommonOptions *self) {
  static thread_local unsigned long long held;
  return [](const std::optional<quint64> &given) -> unsigned long long * {
    if (!given) return nullptr;
    held = static_cast<unsigned long long>(*given);
    return &held;
  }(self->m_maximumReceiveMessageSize);
}

//  writes the data member std::optional<quint64>
//      QGrpcCommonOptions::m_maximumReceiveMessageSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QGrpcCommonOptions27m_maximumReceiveMessageSize(
    QGrpcCommonOptions *self,
    const unsigned long long *value) {
  self->m_maximumReceiveMessageSize = value ? std::optional<quint64>(static_cast<quint64>(*value)) : std::optional<quint64>();
}

//  reads the data member std::optional<QtGrpc::CompressionAlgorithm>
//      QGrpcCommonOptions::m_requestCompression
extern "C" Q_DECL_EXPORT
long long *ritual_get_18QGrpcCommonOptions20m_requestCompression(
    QGrpcCommonOptions *self) {
  static thread_local long long held;
  return [](const std::optional<QtGrpc::CompressionAlgorithm> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_requestCompression);
}

//  writes the data member std::optional<QtGrpc::CompressionAlgorithm>
//      QGrpcCommonOptions::m_requestCompression
extern "C" Q_DECL_EXPORT
void ritual_set_18QGrpcCommonOptions20m_requestCompression(
    QGrpcCommonOptions *self,
    const long long *value) {
  self->m_requestCompression = value ? std::optional<QtGrpc::CompressionAlgorithm>(static_cast<QtGrpc::CompressionAlgorithm>(*value)) : std::optional<QtGrpc::CompressionAlgorithm>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGrpcCommonOptions, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcCommonOptions() {
  return new QMetaType(QMetaType::fromType<QGrpcCommonOptions>());
}
