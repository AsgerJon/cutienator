//  Written by hand: the rituals of Qt's lists of numbers, as
//  'QList<int>' and 'QList<qreal>'. A number is no class the dev tooling
//  writes a cute class for, so no ritual file of a class holds these, as
//  'q_url.cpp' holds the rituals of the list of QUrl. One kind for each
//  number that is one type on every system: 'QList<uint>' and
//  'QList<QRgb>' are 'QList<quint32>'. A number crosses as the number C
//  has for it, 'qsizetype' as 'long long', which is as wide everywhere.
//  See 'ListExpert.getNumberKinds' of the dev tooling. Added by hand on
//  2026-12-22: ritual_cute_list_of_bytes and ritual_cute_list_copy_quint8
//  (the ledger's P208), and ritual_cute_list_data_quint8 (P215).
#include <QtCore/qglobal.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QList<int>::QList()
extern "C" Q_DECL_EXPORT
QList<int> *ritual_list_make_int() {
  return new QList<int>();
}

//  void QList<int>::append(const int &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_int(QList<int> *self, int element) {
  self->append(element);
}

//  qsizetype QList<int>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_int(const QList<int> *self) {
  return self->size();
}

//  const int &QList<int>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
int ritual_list_at_int(const QList<int> *self, long long index) {
  return self->at(index);
}

//  QList<int>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_int(QList<int> *self) {
  delete self;
}

//  QList<qreal>::QList()
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_list_make_qreal() {
  return new QList<qreal>();
}

//  void QList<qreal>::append(const qreal &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qreal(QList<qreal> *self, double element) {
  self->append(qreal(element));
}

//  qsizetype QList<qreal>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qreal(const QList<qreal> *self) {
  return self->size();
}

//  const qreal &QList<qreal>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
double ritual_list_at_qreal(const QList<qreal> *self, long long index) {
  return self->at(index);
}

//  QList<qreal>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qreal(QList<qreal> *self) {
  delete self;
}

//  QList<float>::QList()
extern "C" Q_DECL_EXPORT
QList<float> *ritual_list_make_float() {
  return new QList<float>();
}

//  void QList<float>::append(const float &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_float(QList<float> *self, float element) {
  self->append(element);
}

//  qsizetype QList<float>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_float(const QList<float> *self) {
  return self->size();
}

//  const float &QList<float>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
float ritual_list_at_float(const QList<float> *self, long long index) {
  return self->at(index);
}

//  QList<float>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_float(QList<float> *self) {
  delete self;
}

//  QList<quint32>::QList()
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_list_make_quint32() {
  return new QList<quint32>();
}

//  void QList<quint32>::append(const quint32 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_quint32(QList<quint32> *self, unsigned int element) {
  self->append(quint32(element));
}

//  qsizetype QList<quint32>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_quint32(const QList<quint32> *self) {
  return self->size();
}

//  const quint32 &QList<quint32>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
unsigned int ritual_list_at_quint32(
    const QList<quint32> *self,
    long long index) {
  return self->at(index);
}

//  QList<quint32>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_quint32(QList<quint32> *self) {
  delete self;
}

//  QList<qint64>::QList()
extern "C" Q_DECL_EXPORT
QList<qint64> *ritual_list_make_qint64() {
  return new QList<qint64>();
}

//  void QList<qint64>::append(const qint64 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qint64(QList<qint64> *self, long long element) {
  self->append(qint64(element));
}

//  qsizetype QList<qint64>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qint64(const QList<qint64> *self) {
  return self->size();
}

//  const qint64 &QList<qint64>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
long long ritual_list_at_qint64(const QList<qint64> *self, long long index) {
  return self->at(index);
}

//  QList<qint64>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qint64(QList<qint64> *self) {
  delete self;
}

//  QList<quint64>::QList()
extern "C" Q_DECL_EXPORT
QList<quint64> *ritual_list_make_quint64() {
  return new QList<quint64>();
}

//  void QList<quint64>::append(const quint64 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_quint64(
    QList<quint64> *self,
    unsigned long long element) {
  self->append(quint64(element));
}

//  qsizetype QList<quint64>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_quint64(const QList<quint64> *self) {
  return self->size();
}

//  const quint64 &QList<quint64>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_list_at_quint64(
    const QList<quint64> *self,
    long long index) {
  return self->at(index);
}

//  QList<quint64>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_quint64(QList<quint64> *self) {
  delete self;
}

//  QList<qsizetype>::QList()
extern "C" Q_DECL_EXPORT
QList<qsizetype> *ritual_list_make_qsizetype() {
  return new QList<qsizetype>();
}

//  void QList<qsizetype>::append(const qsizetype &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qsizetype(QList<qsizetype> *self, long long element) {
  self->append(qsizetype(element));
}

//  qsizetype QList<qsizetype>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qsizetype(const QList<qsizetype> *self) {
  return self->size();
}

//  const qsizetype &QList<qsizetype>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
long long ritual_list_at_qsizetype(
    const QList<qsizetype> *self,
    long long index) {
  return self->at(index);
}

//  QList<qsizetype>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qsizetype(QList<qsizetype> *self) {
  delete self;
}

//  QList<qint16>::QList()
extern "C" Q_DECL_EXPORT
QList<qint16> *ritual_list_make_qint16() {
  return new QList<qint16>();
}

//  void QList<qint16>::append(const qint16 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qint16(QList<qint16> *self, short element) {
  self->append(qint16(element));
}

//  qsizetype QList<qint16>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qint16(const QList<qint16> *self) {
  return self->size();
}

//  const qint16 &QList<qint16>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
short ritual_list_at_qint16(const QList<qint16> *self, long long index) {
  return self->at(index);
}

//  QList<qint16>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qint16(QList<qint16> *self) {
  delete self;
}

//  QList<quint16>::QList()
extern "C" Q_DECL_EXPORT
QList<quint16> *ritual_list_make_quint16() {
  return new QList<quint16>();
}

//  void QList<quint16>::append(const quint16 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_quint16(QList<quint16> *self, unsigned short element) {
  self->append(quint16(element));
}

//  qsizetype QList<quint16>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_quint16(const QList<quint16> *self) {
  return self->size();
}

//  const quint16 &QList<quint16>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
unsigned short ritual_list_at_quint16(
    const QList<quint16> *self,
    long long index) {
  return self->at(index);
}

//  QList<quint16>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_quint16(QList<quint16> *self) {
  delete self;
}

//  QList<quint8>::QList()
extern "C" Q_DECL_EXPORT
QList<quint8> *ritual_list_make_quint8() {
  return new QList<quint8>();
}

//  void QList<quint8>::append(const quint8 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_quint8(QList<quint8> *self, unsigned char element) {
  self->append(quint8(element));
}

//  qsizetype QList<quint8>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_quint8(const QList<quint8> *self) {
  return self->size();
}

//  const quint8 &QList<quint8>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
unsigned char ritual_list_at_quint8(
    const QList<quint8> *self,
    long long index) {
  return self->at(index);
}

//  QList<quint8>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_quint8(QList<quint8> *self) {
  delete self;
}

//  QList<quint8>::QList(InputIterator first, InputIterator last): a new
//  list of the bytes of a piece of memory, in one step. Added by hand on
//  2026-12-22 (the ledger's P208), for a function of Qt that takes a list
//  of bytes by its address and removes it; see 'QList._bytesToOwn'.
extern "C" Q_DECL_EXPORT
QList<quint8> *ritual_cute_list_of_bytes(
    const unsigned char *memory,
    long long size) {
  return new QList<quint8>(memory, memory + size);
}

//  QList<quint8>::QList(const QList<quint8> &other), as the one above
extern "C" Q_DECL_EXPORT
QList<quint8> *ritual_cute_list_copy_quint8(const QList<quint8> *other) {
  return new QList<quint8>(*other);
}

//  QList<qint8>::QList()
extern "C" Q_DECL_EXPORT
QList<qint8> *ritual_list_make_qint8() {
  return new QList<qint8>();
}

//  void QList<qint8>::append(const qint8 &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qint8(QList<qint8> *self, signed char element) {
  self->append(qint8(element));
}

//  qsizetype QList<qint8>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qint8(const QList<qint8> *self) {
  return self->size();
}

//  const qint8 &QList<qint8>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
signed char ritual_list_at_qint8(const QList<qint8> *self, long long index) {
  return self->at(index);
}

//  QList<qint8>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qint8(QList<qint8> *self) {
  delete self;
}

//  QList<bool>::QList()
extern "C" Q_DECL_EXPORT
QList<bool> *ritual_list_make_bool() {
  return new QList<bool>();
}

//  void QList<bool>::append(const bool &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_bool(QList<bool> *self, bool element) {
  self->append(element);
}

//  qsizetype QList<bool>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_bool(const QList<bool> *self) {
  return self->size();
}

//  const bool &QList<bool>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
bool ritual_list_at_bool(const QList<bool> *self, long long index) {
  return self->at(index);
}

//  QList<bool>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_bool(QList<bool> *self) {
  delete self;
}

//  The QMetaType of each kind above, as QMetaType::fromType gives it, and
//  its QMetaSequence or QMetaAssociation, as fromContainer gives it
//  (added by hand on 2026-12-06, as MetaTypeExpert writes it for the
//  kinds of a class): Qt knows such a type by its name only once
//  something has registered it.

//  the QMetaType of QList<int>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_int() {
  return new QMetaType(QMetaType::fromType<QList<int>>());
}

//  the QMetaType of QList<qreal>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_qreal() {
  return new QMetaType(QMetaType::fromType<QList<qreal>>());
}

//  the QMetaType of QList<float>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_float() {
  return new QMetaType(QMetaType::fromType<QList<float>>());
}

//  the QMetaType of QList<quint32>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_quint32() {
  return new QMetaType(QMetaType::fromType<QList<quint32>>());
}

//  the QMetaType of QList<qint64>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_qint64() {
  return new QMetaType(QMetaType::fromType<QList<qint64>>());
}

//  the QMetaType of QList<quint64>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_quint64() {
  return new QMetaType(QMetaType::fromType<QList<quint64>>());
}

//  the QMetaType of QList<qsizetype>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_qsizetype() {
  return new QMetaType(QMetaType::fromType<QList<qsizetype>>());
}

//  the QMetaType of QList<qint16>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_qint16() {
  return new QMetaType(QMetaType::fromType<QList<qint16>>());
}

//  the QMetaType of QList<quint16>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_quint16() {
  return new QMetaType(QMetaType::fromType<QList<quint16>>());
}

//  the QMetaType of QList<quint8>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_quint8() {
  return new QMetaType(QMetaType::fromType<QList<quint8>>());
}

//  the QMetaType of QList<qint8>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_qint8() {
  return new QMetaType(QMetaType::fromType<QList<qint8>>());
}

//  the QMetaType of QList<bool>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_bool() {
  return new QMetaType(QMetaType::fromType<QList<bool>>());
}

//  the QMetaSequence of QList<int>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_int() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<int>>());
}

//  the QMetaSequence of QList<qreal>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_qreal() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<qreal>>());
}

//  the QMetaSequence of QList<float>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_float() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<float>>());
}

//  the QMetaSequence of QList<quint32>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_quint32() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<quint32>>());
}

//  the QMetaSequence of QList<qint64>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_qint64() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<qint64>>());
}

//  the QMetaSequence of QList<quint64>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_quint64() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<quint64>>());
}

//  the QMetaSequence of QList<qsizetype>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_qsizetype() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<qsizetype>>());
}

//  the QMetaSequence of QList<qint16>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_qint16() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<qint16>>());
}

//  the QMetaSequence of QList<quint16>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_quint16() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<quint16>>());
}

//  the QMetaSequence of QList<quint8>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_quint8() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<quint8>>());
}

//  the QMetaSequence of QList<qint8>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_qint8() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<qint8>>());
}

//  the QMetaSequence of QList<bool>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_bool() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<bool>>());
}

//  Where the bytes of a 'QList<uchar>' begin, for Python to copy them, as
//  those of 'QCustom3DVolume::textureData'. Written by hand on 2026-12-22
//  (the ledger's P215).
extern "C" Q_DECL_EXPORT
const uchar *ritual_cute_list_data_quint8(const QList<quint8> *self) {
  return self->constData();
}
