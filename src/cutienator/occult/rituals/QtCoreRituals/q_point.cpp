//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpoint.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  rituals for functions the generator leaves out: 2. Kept as it is when the
//  generator runs again.
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>
#include <QtCore/QPoint>

//  QPoint::QPoint()
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN6QPointC1Ev() {
  return new QPoint();
}

//  QPoint::QPoint(int xpos, int ypos)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN6QPointC1Eii(int xpos, int ypos) {
  return new QPoint(xpos, ypos);
}

//  bool QPoint::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QPoint6isNullEv(const QPoint *self) {
  return self->isNull();
}

//  int QPoint::x() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QPoint1xEv(const QPoint *self) {
  return self->x();
}

//  int QPoint::y() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QPoint1yEv(const QPoint *self) {
  return self->y();
}

//  void QPoint::setX(int x)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPoint4setXEi(QPoint *self, int x) {
  self->setX(x);
}

//  void QPoint::setY(int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPoint4setYEi(QPoint *self, int y) {
  self->setY(y);
}

//  int QPoint::manhattanLength() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QPoint15manhattanLengthEv(const QPoint *self) {
  return self->manhattanLength();
}

//  QPoint QPoint::transposed() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK6QPoint10transposedEv(const QPoint *self) {
  return new QPoint(self->transposed());
}

//  QPoint &QPoint::operator+=(const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPointpLERKS_(QPoint *self, const QPoint *p) {
  self->operator+=(*p);
}

//  QPoint &QPoint::operator-=(const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPointmIERKS_(QPoint *self, const QPoint *p) {
  self->operator-=(*p);
}

//  QPoint &QPoint::operator*=(float factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPointmLEf(QPoint *self, float factor) {
  self->operator*=(factor);
}

//  QPoint &QPoint::operator*=(double factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPointmLEd(QPoint *self, double factor) {
  self->operator*=(factor);
}

//  QPoint &QPoint::operator*=(int factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPointmLEi(QPoint *self, int factor) {
  self->operator*=(factor);
}

//  QPoint &QPoint::operator/=(qreal divisor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPointdVEd(QPoint *self, qreal divisor) {
  self->operator/=(divisor);
}

//  int QPoint::dotProduct(const QPoint &p1, const QPoint &p2)
extern "C" Q_DECL_EXPORT
int ritual_ZN6QPoint10dotProductERKS_S1_(
    const QPoint *p1,
    const QPoint *p2) {
  return QPoint::dotProduct(*p1, *p2);
}

//  bool operator==(const QPoint &lhs, const QPoint &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK6QPointS1_(const QPoint *lhs, const QPoint *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPoint &lhs, const QPoint &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK6QPointS1_(const QPoint *lhs, const QPoint *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QPoint operator+(const QPoint &p1, const QPoint &p2)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZplRK6QPointS1_(const QPoint *p1, const QPoint *p2) {
  return new QPoint(operator+(*p1, *p2));
}

//  QPoint operator-(const QPoint &p1, const QPoint &p2)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZmiRK6QPointS1_(const QPoint *p1, const QPoint *p2) {
  return new QPoint(operator-(*p1, *p2));
}

//  QPoint operator*(const QPoint &p, float factor)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZmlRK6QPointf(const QPoint *p, float factor) {
  return new QPoint(operator*(*p, factor));
}

//  QPoint operator*(const QPoint &p, double factor)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZmlRK6QPointd(const QPoint *p, double factor) {
  return new QPoint(operator*(*p, factor));
}

//  QPoint operator*(const QPoint &p, int factor)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZmlRK6QPointi(const QPoint *p, int factor) {
  return new QPoint(operator*(*p, factor));
}

//  QPoint operator*(float factor, const QPoint &p)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZmlfRK6QPoint(float factor, const QPoint *p) {
  return new QPoint(operator*(factor, *p));
}

//  QPoint operator*(double factor, const QPoint &p)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZmldRK6QPoint(double factor, const QPoint *p) {
  return new QPoint(operator*(factor, *p));
}

//  QPoint operator*(int factor, const QPoint &p)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZmliRK6QPoint(int factor, const QPoint *p) {
  return new QPoint(operator*(factor, *p));
}

//  QPoint operator+(const QPoint &p)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZpsRK6QPoint(const QPoint *p) {
  return new QPoint(operator+(*p));
}

//  QPoint operator-(const QPoint &p)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZngRK6QPoint(const QPoint *p) {
  return new QPoint(operator-(*p));
}

//  QPoint operator/(const QPoint &p, qreal c)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZdvRK6QPointd(const QPoint *p, qreal c) {
  return new QPoint(operator/(*p, c));
}

//  QPointF QPoint::toPointF() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK6QPoint8toPointFEv(const QPoint *self) {
  return new QPointF(self->toPointF());
}

//  QPoint::QPoint(Representation xpos, Representation ypos)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN6QPointC1EN9QtPrivate16QCheckedIntegers11QCheckedIntIiNS1_13SafeCheckImplIiEENS1_18AssertReportPolicyEEES6_(
    const QPoint::Representation *xpos,
    const QPoint::Representation *ypos) {
  return new QPoint(*xpos, *ypos);
}

//  QPoint::~QPoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QPointD1Ev(QPoint *self) {
  delete self;
}

//  QList<QPoint>::QList()
extern "C" Q_DECL_EXPORT
QList<QPoint> *ritual_list_make_QPoint() {
  return new QList<QPoint>();
}

//  void QList<QPoint>::append(const QPoint &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPoint(QList<QPoint> *self, const QPoint *element) {
  self->append(*element);
}

//  qsizetype QList<QPoint>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPoint(const QList<QPoint> *self) {
  return self->size();
}

//  const QPoint &QList<QPoint>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_list_at_QPoint(const QList<QPoint> *self, long long index) {
  return new QPoint(self->at(index));
}

//  QList<QPoint>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPoint(QList<QPoint> *self) {
  delete self;
}

//  int &QPoint::rx()
extern "C" Q_DECL_EXPORT
int *ritual_ZN6QPoint2rxEv(
    QPoint *self) {
  return &(self->rx());
}

//  int &QPoint::ry()
extern "C" Q_DECL_EXPORT
int *ritual_ZN6QPoint2ryEv(
    QPoint *self) {
  return &(self->ry());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPoint::QPoint(const QPoint &other)
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN6QPointC1ERKS_(const QPoint *other) {
  return new QPoint(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPoint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPoint() {
  return new QMetaType(QMetaType::fromType<QPoint>());
}

//  the QMetaType of QList<QPoint>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPoint() {
  return new QMetaType(QMetaType::fromType<QList<QPoint>>());
}

//  the QMetaSequence of QList<QPoint>, as QMetaSequence::fromContainer gives
//      it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPoint() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPoint>>());
}
