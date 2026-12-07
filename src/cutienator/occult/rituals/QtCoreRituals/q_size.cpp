//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qsize.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  rituals for functions the generator leaves out: 2. Kept as it is when the
//  generator runs again.
#include <QtCore/qsize.h>
#include <QtCore/qmargins.h>
#include <QtCore/qlist.h>
#include <QtCore/QSize>

//  QSize::QSize()
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1Ev() {
  return new QSize();
}

//  QSize::QSize(int w, int h)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1Eii(int w, int h) {
  return new QSize(w, h);
}

//  bool QSize::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSize6isNullEv(const QSize *self) {
  return self->isNull();
}

//  bool QSize::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSize7isEmptyEv(const QSize *self) {
  return self->isEmpty();
}

//  bool QSize::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QSize7isValidEv(const QSize *self) {
  return self->isValid();
}

//  int QSize::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QSize5widthEv(const QSize *self) {
  return self->width();
}

//  int QSize::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QSize6heightEv(const QSize *self) {
  return self->height();
}

//  void QSize::setWidth(int w)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize8setWidthEi(QSize *self, int w) {
  self->setWidth(w);
}

//  void QSize::setHeight(int h)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize9setHeightEi(QSize *self, int h) {
  self->setHeight(h);
}

//  void QSize::transpose()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize9transposeEv(QSize *self) {
  self->transpose();
}

//  QSize QSize::transposed() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize10transposedEv(const QSize *self) {
  return new QSize(self->transposed());
}

//  void QSize::scale(int w, int h, Qt::AspectRatioMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize5scaleEiiN2Qt15AspectRatioModeE(
    QSize *self,
    int w,
    int h,
    Qt::AspectRatioMode mode) {
  self->scale(w, h, mode);
}

//  void QSize::scale(const QSize &s, Qt::AspectRatioMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSize5scaleERKS_N2Qt15AspectRatioModeE(
    QSize *self,
    const QSize *s,
    Qt::AspectRatioMode mode) {
  self->scale(*s, mode);
}

//  QSize QSize::scaled(int w, int h, Qt::AspectRatioMode mode) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize6scaledEiiN2Qt15AspectRatioModeE(
    const QSize *self,
    int w,
    int h,
    Qt::AspectRatioMode mode) {
  return new QSize(self->scaled(w, h, mode));
}

//  QSize QSize::scaled(const QSize &s, Qt::AspectRatioMode mode) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize6scaledERKS_N2Qt15AspectRatioModeE(
    const QSize *self,
    const QSize *s,
    Qt::AspectRatioMode mode) {
  return new QSize(self->scaled(*s, mode));
}

//  QSize QSize::expandedTo(const QSize &a0) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize10expandedToERKS_(
    const QSize *self,
    const QSize *a0) {
  return new QSize(self->expandedTo(*a0));
}

//  QSize QSize::boundedTo(const QSize &a0) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize9boundedToERKS_(const QSize *self, const QSize *a0) {
  return new QSize(self->boundedTo(*a0));
}

//  QSize QSize::grownBy(QMargins m) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize7grownByE8QMargins(
    const QSize *self,
    const QMargins *m) {
  return new QSize(self->grownBy(*m));
}

//  QSize QSize::shrunkBy(QMargins m) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK5QSize8shrunkByE8QMargins(
    const QSize *self,
    const QMargins *m) {
  return new QSize(self->shrunkBy(*m));
}

//  QSize &QSize::operator+=(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizepLERKS_(QSize *self, const QSize *a0) {
  self->operator+=(*a0);
}

//  QSize &QSize::operator-=(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizemIERKS_(QSize *self, const QSize *a0) {
  self->operator-=(*a0);
}

//  QSize &QSize::operator*=(qreal c)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizemLEd(QSize *self, qreal c) {
  self->operator*=(c);
}

//  QSize &QSize::operator/=(qreal c)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizedVEd(QSize *self, qreal c) {
  self->operator/=(c);
}

//  bool operator==(const QSize &lhs, const QSize &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK5QSizeS1_(const QSize *lhs, const QSize *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QSize &lhs, const QSize &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK5QSizeS1_(const QSize *lhs, const QSize *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QSize operator+(const QSize &s1, const QSize &s2)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZplRK5QSizeS1_(const QSize *s1, const QSize *s2) {
  return new QSize(operator+(*s1, *s2));
}

//  QSize operator-(const QSize &s1, const QSize &s2)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZmiRK5QSizeS1_(const QSize *s1, const QSize *s2) {
  return new QSize(operator-(*s1, *s2));
}

//  QSize operator*(const QSize &s, qreal c)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZmlRK5QSized(const QSize *s, qreal c) {
  return new QSize(operator*(*s, c));
}

//  QSize operator*(qreal c, const QSize &s)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZmldRK5QSize(qreal c, const QSize *s) {
  return new QSize(operator*(c, *s));
}

//  QSize operator/(const QSize &s, qreal c)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZdvRK5QSized(const QSize *s, qreal c) {
  return new QSize(operator/(*s, c));
}

//  QSizeF QSize::toSizeF() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK5QSize7toSizeFEv(const QSize *self) {
  return new QSizeF(self->toSizeF());
}

//  QSize::QSize(Representation w, Representation h)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1EN9QtPrivate16QCheckedIntegers11QCheckedIntIiNS1_13SafeCheckImplIiEENS1_18AssertReportPolicyEEES6_(
    const QSize::Representation *w,
    const QSize::Representation *h) {
  return new QSize(*w, *h);
}

//  QSize::~QSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QSizeD1Ev(QSize *self) {
  delete self;
}

//  QList<QSize>::QList()
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_list_make_QSize() {
  return new QList<QSize>();
}

//  void QList<QSize>::append(const QSize &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSize(QList<QSize> *self, const QSize *element) {
  self->append(*element);
}

//  qsizetype QList<QSize>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSize(const QList<QSize> *self) {
  return self->size();
}

//  const QSize &QList<QSize>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSize *ritual_list_at_QSize(const QList<QSize> *self, long long index) {
  return new QSize(self->at(index));
}

//  QList<QSize>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSize(QList<QSize> *self) {
  delete self;
}

//  int &QSize::rwidth()
extern "C" Q_DECL_EXPORT
int *ritual_ZN5QSize6rwidthEv(
    QSize *self) {
  return &(self->rwidth());
}

//  int &QSize::rheight()
extern "C" Q_DECL_EXPORT
int *ritual_ZN5QSize7rheightEv(
    QSize *self) {
  return &(self->rheight());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSize::QSize(const QSize &other)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN5QSizeC1ERKS_(const QSize *other) {
  return new QSize(*other);
}

//  Added by hand on 2026-11-30: the rituals of QHash<QString, QSize>, which
//  the cute class calls; written as the generator writes those of other
//  maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QString, QSize>: QHash<QString, QSize>()
extern "C" Q_DECL_EXPORT
QHash<QString, QSize> *ritual_map_make_QHash_QString_QSize() {
  return new QHash<QString, QSize>();
}

//  QHash<QString, QSize>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QSize(
    QHash<QString, QSize> *self,
    const QString *key,
    const QSize *value) {
  self->insert(*key, *value);
}

//  QHash<QString, QSize>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QSize(
    const QHash<QString, QSize> *self) {
  return self->size();
}

//  QHash<QString, QSize>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QHash_QString_QSize(
    const QHash<QString, QSize> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QSize>: the value at a place
extern "C" Q_DECL_EXPORT
QSize *ritual_map_value_QHash_QString_QSize(
    const QHash<QString, QSize> *self,
    long long index) {
  return new QSize(*std::next(self->constBegin(), index));
}

//  QHash<QString, QSize>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QSize(
    const QHash<QString, QSize> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QSize>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSize *ritual_map_get_QHash_QString_QSize(
    const QHash<QString, QSize> *self,
    const QString *key) {
  return new QSize(self->value(*key));
}

//  QHash<QString, QSize>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QSize(QHash<QString, QSize> *self) {
  delete self;
}

//  Added by hand on 2026-11-30: the rituals of QMap<int, QSize>, which the
//  cute class calls; written as the generator writes those of other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QSize>: QMap<int, QSize>()
extern "C" Q_DECL_EXPORT
QMap<int, QSize> *ritual_map_make_QMap_int_QSize() {
  return new QMap<int, QSize>();
}

//  QMap<int, QSize>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QSize(
    QMap<int, QSize> *self,
    int key,
    const QSize *value) {
  self->insert(key, *value);
}

//  QMap<int, QSize>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QSize(
    const QMap<int, QSize> *self) {
  return self->size();
}

//  QMap<int, QSize>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QSize(
    const QMap<int, QSize> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QSize>: the value at a place
extern "C" Q_DECL_EXPORT
QSize *ritual_map_value_QMap_int_QSize(
    const QMap<int, QSize> *self,
    long long index) {
  return new QSize(*std::next(self->constBegin(), index));
}

//  QMap<int, QSize>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QSize(
    const QMap<int, QSize> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QSize>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSize *ritual_map_get_QMap_int_QSize(
    const QMap<int, QSize> *self,
    int key) {
  return new QSize(self->value(key));
}

//  QMap<int, QSize>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QSize(QMap<int, QSize> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSize, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSize() {
  return new QMetaType(QMetaType::fromType<QSize>());
}

//  the QMetaType of QList<QSize>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSize() {
  return new QMetaType(QMetaType::fromType<QList<QSize>>());
}

//  the QMetaSequence of QList<QSize>, as QMetaSequence::fromContainer gives
//      it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSize() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSize>>());
}

//  the QMetaType of QMap<int, QSize>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QSize() {
  return new QMetaType(QMetaType::fromType<QMap<int, QSize>>());
}

//  the QMetaAssociation of QMap<int, QSize>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QSize() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QSize>>());
}

//  the QMetaType of QHash<QString, QSize>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QSize() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QSize>>());
}

//  the QMetaAssociation of QHash<QString, QSize>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QSize() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QSize>>());
}
