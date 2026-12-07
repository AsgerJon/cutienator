//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcryptographichash.h, Qt 6.12.0. Edited by hand on 2026-12-06:
//  ritual_cute_hash_into and ritual_cute_hash_into_parts, for
//  QCryptographicHash.hashInto. Kept as it is when the generator runs
//  again.
#include <QtCore/qcryptographichash.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qbytearray.h>
#include <QtCore/QByteArrayView>
#include <QtCore/QSpan>
#include <cstddef>
#include <vector>

//  QCryptographicHash::QCryptographicHash(Algorithm method)
extern "C" Q_DECL_EXPORT
QCryptographicHash *ritual_ZN18QCryptographicHashC1ENS_9AlgorithmE(
    QCryptographicHash::Algorithm method) {
  return new QCryptographicHash(method);
}

//  QCryptographicHash::QCryptographicHash(QCryptographicHash &&other)
extern "C" Q_DECL_EXPORT
QCryptographicHash *ritual_ZN18QCryptographicHashC1EOS_(
    QCryptographicHash *other) {
  return new QCryptographicHash(std::move(*other));
}

//  QCryptographicHash::~QCryptographicHash()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCryptographicHashD1Ev(QCryptographicHash *self) {
  delete self;
}

//  QCryptographicHash &QCryptographicHash::operator=(QCryptographicHash
//      &&other)
extern "C" Q_DECL_EXPORT
QCryptographicHash *ritual_ZN18QCryptographicHashaSEOS_(
    QCryptographicHash *self,
    QCryptographicHash *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QCryptographicHash::swap(QCryptographicHash &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCryptographicHash4swapERS_(
    QCryptographicHash *self,
    QCryptographicHash *other) {
  self->swap(*other);
}

//  void QCryptographicHash::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCryptographicHash5resetEv(QCryptographicHash *self) {
  self->reset();
}

//  Algorithm QCryptographicHash::algorithm() const
extern "C" Q_DECL_EXPORT
QCryptographicHash::Algorithm ritual_ZNK18QCryptographicHash9algorithmEv(
    const QCryptographicHash *self) {
  return self->algorithm();
}

#if QT_DEPRECATED_SINCE(6, 4)
//  void QCryptographicHash::addData(const char *data, qsizetype length)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCryptographicHash7addDataEPKcx(
    QCryptographicHash *self,
    const char *data,
    qsizetype length) {
  self->addData(data, length);
}
#endif  // QT_DEPRECATED_SINCE(6, 4)

//  void QCryptographicHash::addData(QByteArrayView data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCryptographicHash7addDataE14QByteArrayView(
    QCryptographicHash *self,
    const QByteArrayView *data) {
  self->addData(*data);
}

//  bool QCryptographicHash::addData(QIODevice *device)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCryptographicHash7addDataEP9QIODevice(
    QCryptographicHash *self,
    QIODevice *device) {
  return self->addData(device);
}

//  QByteArray QCryptographicHash::result() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QCryptographicHash6resultEv(
    const QCryptographicHash *self) {
  return new QByteArray(self->result());
}

//  QByteArrayView QCryptographicHash::resultView() const
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZNK18QCryptographicHash10resultViewEv(
    const QCryptographicHash *self) {
  return new QByteArrayView(self->resultView());
}

//  QByteArray QCryptographicHash::hash(QByteArrayView data, Algorithm
//      method)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QCryptographicHash4hashE14QByteArrayViewNS_9AlgorithmE(
    const QByteArrayView *data,
    QCryptographicHash::Algorithm method) {
  return new QByteArray(QCryptographicHash::hash(*data, method));
}

//  QByteArrayView QCryptographicHash::hashInto(QSpan<char> buffer,
//      QByteArrayView data, Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN18QCryptographicHash8hashIntoE5QSpanIcLm18446744073709551615EE14QByteArrayViewNS_9AlgorithmE(
    const QSpan<char> *buffer,
    const QByteArrayView *data,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          *buffer,
          *data,
          method));
}

//  QByteArrayView QCryptographicHash::hashInto(QSpan<uchar> buffer,
//      QByteArrayView data, Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN18QCryptographicHash8hashIntoE5QSpanIhLm18446744073709551615EE14QByteArrayViewNS_9AlgorithmE(
    const QSpan<uchar> *buffer,
    const QByteArrayView *data,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          *buffer,
          *data,
          method));
}

//  QByteArrayView QCryptographicHash::hashInto(QSpan<std::byte> buffer,
//      QByteArrayView data, Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN18QCryptographicHash8hashIntoE5QSpanISt4byteLm18446744073709551615EE14QByteArrayViewNS_9AlgorithmE(
    const QSpan<std::byte> *buffer,
    const QByteArrayView *data,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          *buffer,
          *data,
          method));
}

//  QByteArrayView QCryptographicHash::hashInto(QSpan<char> buffer,
//      QSpan<const QByteArrayView> data, Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN18QCryptographicHash8hashIntoE5QSpanIcLm18446744073709551615EES0_IK14QByteArrayViewLm18446744073709551615EENS_9AlgorithmE(
    const QSpan<char> *buffer,
    const QSpan<const QByteArrayView> *data,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          *buffer,
          *data,
          method));
}

//  QByteArrayView QCryptographicHash::hashInto(QSpan<uchar> buffer,
//      QSpan<const QByteArrayView> data, Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN18QCryptographicHash8hashIntoE5QSpanIhLm18446744073709551615EES0_IK14QByteArrayViewLm18446744073709551615EENS_9AlgorithmE(
    const QSpan<uchar> *buffer,
    const QSpan<const QByteArrayView> *data,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          *buffer,
          *data,
          method));
}

//  QByteArrayView QCryptographicHash::hashInto(QSpan<std::byte> buffer,
//      QSpan<const QByteArrayView> data, Algorithm method)
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_ZN18QCryptographicHash8hashIntoE5QSpanISt4byteLm18446744073709551615EES0_IK14QByteArrayViewLm18446744073709551615EENS_9AlgorithmE(
    const QSpan<std::byte> *buffer,
    const QSpan<const QByteArrayView> *data,
    QCryptographicHash::Algorithm method) {
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          *buffer,
          *data,
          method));
}

//  int QCryptographicHash::hashLength(Algorithm method)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QCryptographicHash10hashLengthENS_9AlgorithmE(
    QCryptographicHash::Algorithm method) {
  return QCryptographicHash::hashLength(method);
}

//  bool QCryptographicHash::supportsAlgorithm(Algorithm method)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCryptographicHash17supportsAlgorithmENS_9AlgorithmE(
    QCryptographicHash::Algorithm method) {
  return QCryptographicHash::supportsAlgorithm(method);
}

//  Added by hand on 2026-12-06, for QCryptographicHash.hashInto: Qt's
//  'QByteArrayView QCryptographicHash::hashInto(QSpan<char> buffer,
//  QByteArrayView data, Algorithm method)' and the same with
//  'QSpan<uchar> buffer'. Python has no QSpan: it hands over where its
//  memory begins and its size, of which the span is made here, and
//  'elements' says what the memory holds, 'char' (0) or 'uchar' (1), as
//  C++ picks the form by the type of the span. The view Qt gives back
//  shows the hash in 'buffer', or is a null one where 'buffer' is too
//  small; Python owns it.
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_cute_hash_into(
    void *buffer,
    qsizetype size,
    int elements,
    const QByteArrayView *data,
    QCryptographicHash::Algorithm method) {
  if (elements == 1) {
    return new QByteArrayView(
        QCryptographicHash::hashInto(
            QSpan<uchar>(static_cast<uchar *>(buffer), size),
            *data,
            method));
  }
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          QSpan<char>(static_cast<char *>(buffer), size),
          *data,
          method));
}

//  Added by hand on 2026-12-06, for QCryptographicHash.hashInto: Qt's
//  'QByteArrayView QCryptographicHash::hashInto(QSpan<char> buffer,
//  QSpan<const QByteArrayView> data, Algorithm method)' and the same with
//  'QSpan<uchar> buffer'. The memory as for ritual_cute_hash_into; the
//  views to hash come as an array of their addresses and its count, as
//  Python holds each view in a cute object of its own: they are copied
//  into one row here, of which the span of views is made.
extern "C" Q_DECL_EXPORT
QByteArrayView *ritual_cute_hash_into_parts(
    void *buffer,
    qsizetype size,
    int elements,
    const QByteArrayView *const *data,
    qsizetype count,
    QCryptographicHash::Algorithm method) {
  std::vector<QByteArrayView> parts;
  parts.reserve(static_cast<std::size_t>(count));
  for (qsizetype index = 0; index < count; ++index)
    parts.push_back(*data[index]);
  const QSpan<const QByteArrayView> views(
      parts.data(), static_cast<qsizetype>(parts.size()));
  if (elements == 1) {
    return new QByteArrayView(
        QCryptographicHash::hashInto(
            QSpan<uchar>(static_cast<uchar *>(buffer), size),
            views,
            method));
  }
  return new QByteArrayView(
      QCryptographicHash::hashInto(
          QSpan<char>(static_cast<char *>(buffer), size),
          views,
          method));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QCryptographicHashPrivate * QCryptographicHash::d
extern "C" Q_DECL_EXPORT
QCryptographicHashPrivate *ritual_get_18QCryptographicHash1d(
    QCryptographicHash *self) {
  return self->d;
}

//  writes the data member QCryptographicHashPrivate * QCryptographicHash::d
extern "C" Q_DECL_EXPORT
void ritual_set_18QCryptographicHash1d(
    QCryptographicHash *self,
    QCryptographicHashPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCryptographicHash, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCryptographicHash() {
  return new QMetaType(QMetaType::fromType<QCryptographicHash>());
}

//  the meta-object moc wrote for QCryptographicHash, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCryptographicHash() {
  return &QCryptographicHash::staticMetaObject;
}
