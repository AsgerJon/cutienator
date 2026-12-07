//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpoint.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  rituals for functions the generator leaves out: 2. Kept as it is when the
//  generator runs again.
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QPointF::QPointF()
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN7QPointFC1Ev() {
  return new QPointF();
}

//  QPointF::QPointF(const QPoint &p)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN7QPointFC1ERK6QPoint(const QPoint *p) {
  return new QPointF(*p);
}

//  QPointF::QPointF(qreal xpos, qreal ypos)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN7QPointFC1Edd(qreal xpos, qreal ypos) {
  return new QPointF(xpos, ypos);
}

//  qreal QPointF::manhattanLength() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QPointF15manhattanLengthEv(const QPointF *self) {
  return self->manhattanLength();
}

//  bool QPointF::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QPointF6isNullEv(const QPointF *self) {
  return self->isNull();
}

//  qreal QPointF::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QPointF1xEv(const QPointF *self) {
  return self->x();
}

//  qreal QPointF::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QPointF1yEv(const QPointF *self) {
  return self->y();
}

//  void QPointF::setX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QPointF4setXEd(QPointF *self, qreal x) {
  self->setX(x);
}

//  void QPointF::setY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QPointF4setYEd(QPointF *self, qreal y) {
  self->setY(y);
}

//  QPointF QPointF::transposed() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK7QPointF10transposedEv(const QPointF *self) {
  return new QPointF(self->transposed());
}

//  QPointF &QPointF::operator+=(const QPointF &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QPointFpLERKS_(QPointF *self, const QPointF *p) {
  self->operator+=(*p);
}

//  QPointF &QPointF::operator-=(const QPointF &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QPointFmIERKS_(QPointF *self, const QPointF *p) {
  self->operator-=(*p);
}

//  QPointF &QPointF::operator*=(qreal c)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QPointFmLEd(QPointF *self, qreal c) {
  self->operator*=(c);
}

//  QPointF &QPointF::operator/=(qreal c)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QPointFdVEd(QPointF *self, qreal c) {
  self->operator/=(c);
}

//  qreal QPointF::dotProduct(const QPointF &p1, const QPointF &p2)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN7QPointF10dotProductERKS_S1_(
    const QPointF *p1,
    const QPointF *p2) {
  return QPointF::dotProduct(*p1, *p2);
}

//  bool operator==(const QPointF &lhs, const QPointF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK7QPointFS1_(const QPointF *lhs, const QPointF *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPointF &lhs, const QPointF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK7QPointFS1_(const QPointF *lhs, const QPointF *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QPointF &lhs, const QPoint &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK7QPointFRK6QPoint(const QPointF *lhs, const QPoint *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPointF &lhs, const QPoint &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK7QPointFRK6QPoint(const QPointF *lhs, const QPoint *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(const QPoint &lhs, const QPointF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK6QPointRK7QPointF(const QPoint *lhs, const QPointF *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPoint &lhs, const QPointF &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK6QPointRK7QPointF(const QPoint *lhs, const QPointF *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QPointF operator+(const QPointF &p1, const QPointF &p2)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZplRK7QPointFS1_(const QPointF *p1, const QPointF *p2) {
  return new QPointF(operator+(*p1, *p2));
}

//  QPointF operator-(const QPointF &p1, const QPointF &p2)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZmiRK7QPointFS1_(const QPointF *p1, const QPointF *p2) {
  return new QPointF(operator-(*p1, *p2));
}

//  QPointF operator*(const QPointF &p, qreal c)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZmlRK7QPointFd(const QPointF *p, qreal c) {
  return new QPointF(operator*(*p, c));
}

//  QPointF operator*(qreal c, const QPointF &p)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZmldRK7QPointF(qreal c, const QPointF *p) {
  return new QPointF(operator*(c, *p));
}

//  QPointF operator+(const QPointF &p)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZpsRK7QPointF(const QPointF *p) {
  return new QPointF(operator+(*p));
}

//  QPointF operator-(const QPointF &p)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZngRK7QPointF(const QPointF *p) {
  return new QPointF(operator-(*p));
}

//  QPointF operator/(const QPointF &p, qreal divisor)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZdvRK7QPointFd(const QPointF *p, qreal divisor) {
  return new QPointF(operator/(*p, divisor));
}

//  QPoint QPointF::toPoint() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK7QPointF7toPointEv(const QPointF *self) {
  return new QPoint(self->toPoint());
}

//  QPointF::~QPointF()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QPointFD1Ev(QPointF *self) {
  delete self;
}

//  QList<QPointF>::QList()
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_list_make_QPointF() {
  return new QList<QPointF>();
}

//  void QList<QPointF>::append(const QPointF &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPointF(QList<QPointF> *self, const QPointF *element) {
  self->append(*element);
}

//  qsizetype QList<QPointF>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPointF(const QList<QPointF> *self) {
  return self->size();
}

//  const QPointF &QList<QPointF>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_list_at_QPointF(
    const QList<QPointF> *self,
    long long index) {
  return new QPointF(self->at(index));
}

//  QList<QPointF>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPointF(QList<QPointF> *self) {
  delete self;
}

//  qreal &QPointF::rx()
extern "C" Q_DECL_EXPORT
qreal *ritual_ZN7QPointF2rxEv(
    QPointF *self) {
  return &(self->rx());
}

//  qreal &QPointF::ry()
extern "C" Q_DECL_EXPORT
qreal *ritual_ZN7QPointF2ryEv(
    QPointF *self) {
  return &(self->ry());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPointF::QPointF(const QPointF &other)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN7QPointFC1ERKS_(const QPointF *other) {
  return new QPointF(*other);
}

//  reads the data member qreal QPointF::xp
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QPointF2xp(QPointF *self) {
  return self->xp;
}

//  writes the data member qreal QPointF::xp
extern "C" Q_DECL_EXPORT
void ritual_set_7QPointF2xp(QPointF *self, qreal value) {
  self->xp = value;
}

//  reads the data member qreal QPointF::yp
extern "C" Q_DECL_EXPORT
qreal ritual_get_7QPointF2yp(QPointF *self) {
  return self->yp;
}

//  writes the data member qreal QPointF::yp
extern "C" Q_DECL_EXPORT
void ritual_set_7QPointF2yp(QPointF *self, qreal value) {
  self->yp = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QList<QPointF>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QPointF>> *ritual_list_make_QList_QPointF() {
  return new QList<QList<QPointF>>();
}

//  void QList<QList<QPointF>>::append(const QList<QPointF> &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QPointF(
    QList<QList<QPointF>> *self,
    const QList<QPointF> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QPointF>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QPointF(const QList<QList<QPointF>> *self) {
  return self->size();
}

//  const QList<QPointF> &QList<QList<QPointF>>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_list_at_QList_QPointF(
    const QList<QList<QPointF>> *self,
    long long index) {
  return new QList<QPointF>(self->at(index));
}

//  QList<QList<QPointF>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QPointF(QList<QList<QPointF>> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPointF, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPointF() {
  return new QMetaType(QMetaType::fromType<QPointF>());
}

//  the QMetaType of QList<QPointF>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPointF() {
  return new QMetaType(QMetaType::fromType<QList<QPointF>>());
}

//  the QMetaSequence of QList<QPointF>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPointF() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPointF>>());
}

//  the QMetaType of QList<QList<QPointF>>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QPointF() {
  return new QMetaType(QMetaType::fromType<QList<QList<QPointF>>>());
}

//  the QMetaSequence of QList<QList<QPointF>>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QPointF() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QPointF>>>());
}
