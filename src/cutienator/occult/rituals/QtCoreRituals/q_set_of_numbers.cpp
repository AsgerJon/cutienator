//  Written by hand on 2026-12-02: the rituals of Qt's sets of numbers,
//  as 'QSet<int>' and 'QSet<quint32>', made as those of its lists of
//  numbers are ('q_list_of_numbers.cpp'): a number is no class the dev
//  tooling writes a cute class for, so no ritual file of a class holds
//  these. One kind for each number that is one type on every system. A
//  set has no places: the element at a place is the one its iteration
//  reaches there. See 'ListExpert.getNumberKinds' of the dev tooling.
#include <QtCore/qglobal.h>
#include <QtCore/qset.h>
#include <iterator>

//  QSet<int>::QSet()
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_qset_make_int() {
  return new QSet<int>();
}

//  void QSet<int>::insert(const int &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_int(QSet<int> *self, int element) {
  self->insert(element);
}

//  qsizetype QSet<int>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_int(const QSet<int> *self) {
  return self->size();
}

//  const int &QSet<int>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
int ritual_qset_at_int(const QSet<int> *self, long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<int>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_int(QSet<int> *self) {
  delete self;
}

//  QSet<qreal>::QSet()
extern "C" Q_DECL_EXPORT
QSet<qreal> *ritual_qset_make_qreal() {
  return new QSet<qreal>();
}

//  void QSet<qreal>::insert(const qreal &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_qreal(QSet<qreal> *self, double element) {
  self->insert(qreal(element));
}

//  qsizetype QSet<qreal>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_qreal(const QSet<qreal> *self) {
  return self->size();
}

//  const qreal &QSet<qreal>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
double ritual_qset_at_qreal(const QSet<qreal> *self, long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<qreal>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_qreal(QSet<qreal> *self) {
  delete self;
}

//  QSet<float>::QSet()
extern "C" Q_DECL_EXPORT
QSet<float> *ritual_qset_make_float() {
  return new QSet<float>();
}

//  void QSet<float>::insert(const float &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_float(QSet<float> *self, float element) {
  self->insert(element);
}

//  qsizetype QSet<float>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_float(const QSet<float> *self) {
  return self->size();
}

//  const float &QSet<float>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
float ritual_qset_at_float(const QSet<float> *self, long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<float>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_float(QSet<float> *self) {
  delete self;
}

//  QSet<quint32>::QSet()
extern "C" Q_DECL_EXPORT
QSet<quint32> *ritual_qset_make_quint32() {
  return new QSet<quint32>();
}

//  void QSet<quint32>::insert(const quint32 &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_quint32(QSet<quint32> *self, unsigned int element) {
  self->insert(quint32(element));
}

//  qsizetype QSet<quint32>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_quint32(const QSet<quint32> *self) {
  return self->size();
}

//  const quint32 &QSet<quint32>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
unsigned int ritual_qset_at_quint32(
    const QSet<quint32> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<quint32>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_quint32(QSet<quint32> *self) {
  delete self;
}

//  QSet<qint64>::QSet()
extern "C" Q_DECL_EXPORT
QSet<qint64> *ritual_qset_make_qint64() {
  return new QSet<qint64>();
}

//  void QSet<qint64>::insert(const qint64 &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_qint64(QSet<qint64> *self, long long element) {
  self->insert(qint64(element));
}

//  qsizetype QSet<qint64>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_qint64(const QSet<qint64> *self) {
  return self->size();
}

//  const qint64 &QSet<qint64>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_at_qint64(const QSet<qint64> *self, long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<qint64>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_qint64(QSet<qint64> *self) {
  delete self;
}

//  QSet<quint64>::QSet()
extern "C" Q_DECL_EXPORT
QSet<quint64> *ritual_qset_make_quint64() {
  return new QSet<quint64>();
}

//  void QSet<quint64>::insert(const quint64 &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_quint64(
    QSet<quint64> *self,
    unsigned long long element) {
  self->insert(quint64(element));
}

//  qsizetype QSet<quint64>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_quint64(const QSet<quint64> *self) {
  return self->size();
}

//  const quint64 &QSet<quint64>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_qset_at_quint64(
    const QSet<quint64> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<quint64>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_quint64(QSet<quint64> *self) {
  delete self;
}

//  QSet<qsizetype>::QSet()
extern "C" Q_DECL_EXPORT
QSet<qsizetype> *ritual_qset_make_qsizetype() {
  return new QSet<qsizetype>();
}

//  void QSet<qsizetype>::insert(const qsizetype &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_qsizetype(QSet<qsizetype> *self, long long element) {
  self->insert(qsizetype(element));
}

//  qsizetype QSet<qsizetype>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_qsizetype(const QSet<qsizetype> *self) {
  return self->size();
}

//  const qsizetype &QSet<qsizetype>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_at_qsizetype(
    const QSet<qsizetype> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<qsizetype>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_qsizetype(QSet<qsizetype> *self) {
  delete self;
}

//  QSet<qint16>::QSet()
extern "C" Q_DECL_EXPORT
QSet<qint16> *ritual_qset_make_qint16() {
  return new QSet<qint16>();
}

//  void QSet<qint16>::insert(const qint16 &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_qint16(QSet<qint16> *self, short element) {
  self->insert(qint16(element));
}

//  qsizetype QSet<qint16>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_qint16(const QSet<qint16> *self) {
  return self->size();
}

//  const qint16 &QSet<qint16>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
short ritual_qset_at_qint16(const QSet<qint16> *self, long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<qint16>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_qint16(QSet<qint16> *self) {
  delete self;
}

//  QSet<quint16>::QSet()
extern "C" Q_DECL_EXPORT
QSet<quint16> *ritual_qset_make_quint16() {
  return new QSet<quint16>();
}

//  void QSet<quint16>::insert(const quint16 &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_quint16(QSet<quint16> *self, unsigned short element) {
  self->insert(quint16(element));
}

//  qsizetype QSet<quint16>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_quint16(const QSet<quint16> *self) {
  return self->size();
}

//  const quint16 &QSet<quint16>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
unsigned short ritual_qset_at_quint16(
    const QSet<quint16> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<quint16>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_quint16(QSet<quint16> *self) {
  delete self;
}

//  QSet<quint8>::QSet()
extern "C" Q_DECL_EXPORT
QSet<quint8> *ritual_qset_make_quint8() {
  return new QSet<quint8>();
}

//  void QSet<quint8>::insert(const quint8 &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_quint8(QSet<quint8> *self, unsigned char element) {
  self->insert(quint8(element));
}

//  qsizetype QSet<quint8>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_quint8(const QSet<quint8> *self) {
  return self->size();
}

//  const quint8 &QSet<quint8>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
unsigned char ritual_qset_at_quint8(
    const QSet<quint8> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<quint8>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_quint8(QSet<quint8> *self) {
  delete self;
}

//  QSet<qint8>::QSet()
extern "C" Q_DECL_EXPORT
QSet<qint8> *ritual_qset_make_qint8() {
  return new QSet<qint8>();
}

//  void QSet<qint8>::insert(const qint8 &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_qint8(QSet<qint8> *self, signed char element) {
  self->insert(qint8(element));
}

//  qsizetype QSet<qint8>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_qint8(const QSet<qint8> *self) {
  return self->size();
}

//  const qint8 &QSet<qint8>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
signed char ritual_qset_at_qint8(const QSet<qint8> *self, long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<qint8>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_qint8(QSet<qint8> *self) {
  delete self;
}

//  QSet<bool>::QSet()
extern "C" Q_DECL_EXPORT
QSet<bool> *ritual_qset_make_bool() {
  return new QSet<bool>();
}

//  void QSet<bool>::insert(const bool &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_bool(QSet<bool> *self, bool element) {
  self->insert(element);
}

//  qsizetype QSet<bool>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_bool(const QSet<bool> *self) {
  return self->size();
}

//  const bool &QSet<bool>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
bool ritual_qset_at_bool(const QSet<bool> *self, long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<bool>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_bool(QSet<bool> *self) {
  delete self;
}
