//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qline.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qline.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QLine::QLine()
extern "C" Q_DECL_EXPORT
QLine *ritual_ZN5QLineC1Ev() {
  return new QLine();
}

//  QLine::QLine(const QPoint &pt1, const QPoint &pt2)
extern "C" Q_DECL_EXPORT
QLine *ritual_ZN5QLineC1ERK6QPointS2_(const QPoint *pt1, const QPoint *pt2) {
  return new QLine(*pt1, *pt2);
}

//  QLine::QLine(int x1, int y1, int x2, int y2)
extern "C" Q_DECL_EXPORT
QLine *ritual_ZN5QLineC1Eiiii(int x1, int y1, int x2, int y2) {
  return new QLine(x1, y1, x2, y2);
}

//  bool QLine::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QLine6isNullEv(const QLine *self) {
  return self->isNull();
}

//  QPoint QLine::p1() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK5QLine2p1Ev(const QLine *self) {
  return new QPoint(self->p1());
}

//  QPoint QLine::p2() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK5QLine2p2Ev(const QLine *self) {
  return new QPoint(self->p2());
}

//  int QLine::x1() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QLine2x1Ev(const QLine *self) {
  return self->x1();
}

//  int QLine::y1() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QLine2y1Ev(const QLine *self) {
  return self->y1();
}

//  int QLine::x2() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QLine2x2Ev(const QLine *self) {
  return self->x2();
}

//  int QLine::y2() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QLine2y2Ev(const QLine *self) {
  return self->y2();
}

//  int QLine::dx() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QLine2dxEv(const QLine *self) {
  return self->dx();
}

//  int QLine::dy() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5QLine2dyEv(const QLine *self) {
  return self->dy();
}

//  void QLine::translate(const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QLine9translateERK6QPoint(QLine *self, const QPoint *p) {
  self->translate(*p);
}

//  void QLine::translate(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QLine9translateEii(QLine *self, int dx, int dy) {
  self->translate(dx, dy);
}

//  QLine QLine::translated(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QLine *ritual_ZNK5QLine10translatedERK6QPoint(
    const QLine *self,
    const QPoint *p) {
  return new QLine(self->translated(*p));
}

//  QLine QLine::translated(int dx, int dy) const
extern "C" Q_DECL_EXPORT
QLine *ritual_ZNK5QLine10translatedEii(const QLine *self, int dx, int dy) {
  return new QLine(self->translated(dx, dy));
}

//  QPoint QLine::center() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK5QLine6centerEv(const QLine *self) {
  return new QPoint(self->center());
}

//  void QLine::setP1(const QPoint &p1)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QLine5setP1ERK6QPoint(QLine *self, const QPoint *p1) {
  self->setP1(*p1);
}

//  void QLine::setP2(const QPoint &p2)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QLine5setP2ERK6QPoint(QLine *self, const QPoint *p2) {
  self->setP2(*p2);
}

//  void QLine::setPoints(const QPoint &p1, const QPoint &p2)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QLine9setPointsERK6QPointS2_(
    QLine *self,
    const QPoint *p1,
    const QPoint *p2) {
  self->setPoints(*p1, *p2);
}

//  void QLine::setLine(int x1, int y1, int x2, int y2)
extern "C" Q_DECL_EXPORT
void ritual_ZN5QLine7setLineEiiii(
    QLine *self,
    int x1,
    int y1,
    int x2,
    int y2) {
  self->setLine(x1, y1, x2, y2);
}

//  QLineF QLine::toLineF() const
extern "C" Q_DECL_EXPORT
QLineF *ritual_ZNK5QLine7toLineFEv(const QLine *self) {
  return new QLineF(self->toLineF());
}

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator==(const QLine &lhs, const QLine &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK5QLineS1_(const QLine *lhs, const QLine *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

#if !QT_CORE_REMOVED_SINCE(6, 8)
//  bool operator!=(const QLine &lhs, const QLine &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK5QLineS1_(const QLine *lhs, const QLine *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // !QT_CORE_REMOVED_SINCE(6, 8)

//  QLine::~QLine()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QLineD1Ev(QLine *self) {
  delete self;
}

//  QList<QLine>::QList()
extern "C" Q_DECL_EXPORT
QList<QLine> *ritual_list_make_QLine() {
  return new QList<QLine>();
}

//  void QList<QLine>::append(const QLine &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLine(QList<QLine> *self, const QLine *element) {
  self->append(*element);
}

//  qsizetype QList<QLine>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLine(const QList<QLine> *self) {
  return self->size();
}

//  const QLine &QList<QLine>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLine *ritual_list_at_QLine(const QList<QLine> *self, long long index) {
  return new QLine(self->at(index));
}

//  QList<QLine>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLine(QList<QLine> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QLine::QLine(const QLine &other)
extern "C" Q_DECL_EXPORT
QLine *ritual_ZN5QLineC1ERKS_(const QLine *other) {
  return new QLine(*other);
}

//  reads the data member QPoint QLine::pt1
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_5QLine3pt1(QLine *self) {
  return &self->pt1;
}

//  writes the data member QPoint QLine::pt1
extern "C" Q_DECL_EXPORT
void ritual_set_5QLine3pt1(QLine *self, const QPoint *value) {
  self->pt1 = *value;
}

//  reads the data member QPoint QLine::pt2
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_5QLine3pt2(QLine *self) {
  return &self->pt2;
}

//  writes the data member QPoint QLine::pt2
extern "C" Q_DECL_EXPORT
void ritual_set_5QLine3pt2(QLine *self, const QPoint *value) {
  self->pt2 = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLine() {
  return new QMetaType(QMetaType::fromType<QLine>());
}

//  the QMetaType of QList<QLine>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLine() {
  return new QMetaType(QMetaType::fromType<QList<QLine>>());
}

//  the QMetaSequence of QList<QLine>, as QMetaSequence::fromContainer gives
//      it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLine() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLine>>());
}
