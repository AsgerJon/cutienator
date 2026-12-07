//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpainter.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qpainter.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>

//  PixmapFragment QPainter::PixmapFragment::create(const QPointF &pos, const
//      QRectF &sourceRect, qreal scaleX, qreal scaleY, qreal rotation, qreal
//      opacity)
extern "C" Q_DECL_EXPORT
QPainter::PixmapFragment *ritual_ZN8QPainter14PixmapFragment6createERK7QPointFRK6QRectFdddd(
    const QPointF *pos,
    const QRectF *sourceRect,
    qreal scaleX,
    qreal scaleY,
    qreal rotation,
    qreal opacity) {
  return new QPainter::PixmapFragment(
      QPainter::PixmapFragment::create(
          *pos,
          *sourceRect,
          scaleX,
          scaleY,
          rotation,
          opacity));
}

//  QPainter::PixmapFragment::~PixmapFragment()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPainter14PixmapFragmentD1Ev(QPainter::PixmapFragment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPainter::PixmapFragment::PixmapFragment()
extern "C" Q_DECL_EXPORT
QPainter::PixmapFragment *ritual_ZN8QPainter14PixmapFragmentC1Ev() {
  return new QPainter::PixmapFragment();
}

//  QPainter::PixmapFragment::PixmapFragment(const QPainter::PixmapFragment
//      &other)
extern "C" Q_DECL_EXPORT
QPainter::PixmapFragment *ritual_ZN8QPainter14PixmapFragmentC1ERKS0_(
    const QPainter::PixmapFragment *other) {
  return new QPainter::PixmapFragment(*other);
}

//  reads the data member qreal QPainter::PixmapFragment::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment1x(
    QPainter::PixmapFragment *self) {
  return self->x;
}

//  writes the data member qreal QPainter::PixmapFragment::x
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment1x(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->x = value;
}

//  reads the data member qreal QPainter::PixmapFragment::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment1y(
    QPainter::PixmapFragment *self) {
  return self->y;
}

//  writes the data member qreal QPainter::PixmapFragment::y
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment1y(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->y = value;
}

//  reads the data member qreal QPainter::PixmapFragment::sourceLeft
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment10sourceLeft(
    QPainter::PixmapFragment *self) {
  return self->sourceLeft;
}

//  writes the data member qreal QPainter::PixmapFragment::sourceLeft
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment10sourceLeft(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->sourceLeft = value;
}

//  reads the data member qreal QPainter::PixmapFragment::sourceTop
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment9sourceTop(
    QPainter::PixmapFragment *self) {
  return self->sourceTop;
}

//  writes the data member qreal QPainter::PixmapFragment::sourceTop
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment9sourceTop(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->sourceTop = value;
}

//  reads the data member qreal QPainter::PixmapFragment::width
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment5width(
    QPainter::PixmapFragment *self) {
  return self->width;
}

//  writes the data member qreal QPainter::PixmapFragment::width
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment5width(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->width = value;
}

//  reads the data member qreal QPainter::PixmapFragment::height
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment6height(
    QPainter::PixmapFragment *self) {
  return self->height;
}

//  writes the data member qreal QPainter::PixmapFragment::height
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment6height(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->height = value;
}

//  reads the data member qreal QPainter::PixmapFragment::scaleX
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment6scaleX(
    QPainter::PixmapFragment *self) {
  return self->scaleX;
}

//  writes the data member qreal QPainter::PixmapFragment::scaleX
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment6scaleX(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->scaleX = value;
}

//  reads the data member qreal QPainter::PixmapFragment::scaleY
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment6scaleY(
    QPainter::PixmapFragment *self) {
  return self->scaleY;
}

//  writes the data member qreal QPainter::PixmapFragment::scaleY
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment6scaleY(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->scaleY = value;
}

//  reads the data member qreal QPainter::PixmapFragment::rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment8rotation(
    QPainter::PixmapFragment *self) {
  return self->rotation;
}

//  writes the data member qreal QPainter::PixmapFragment::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment8rotation(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->rotation = value;
}

//  reads the data member qreal QPainter::PixmapFragment::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_8QPainter14PixmapFragment7opacity(
    QPainter::PixmapFragment *self) {
  return self->opacity;
}

//  writes the data member qreal QPainter::PixmapFragment::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_8QPainter14PixmapFragment7opacity(
    QPainter::PixmapFragment *self,
    qreal value) {
  self->opacity = value;
}

//  QList<QPainter::PixmapFragment>::QList()
extern "C" Q_DECL_EXPORT
QList<QPainter::PixmapFragment> *ritual_list_make_QPainter__PixmapFragment() {
  return new QList<QPainter::PixmapFragment>();
}

//  void QList<QPainter::PixmapFragment>::append(const
//      QPainter::PixmapFragment &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPainter__PixmapFragment(
    QList<QPainter::PixmapFragment> *self,
    const QPainter::PixmapFragment *element) {
  self->append(*element);
}

//  qsizetype QList<QPainter::PixmapFragment>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPainter__PixmapFragment(
    const QList<QPainter::PixmapFragment> *self) {
  return self->size();
}

//  const QPainter::PixmapFragment
//      &QList<QPainter::PixmapFragment>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPainter::PixmapFragment *ritual_list_at_QPainter__PixmapFragment(
    const QList<QPainter::PixmapFragment> *self,
    long long index) {
  return new QPainter::PixmapFragment(self->at(index));
}

//  QList<QPainter::PixmapFragment>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPainter__PixmapFragment(
    QList<QPainter::PixmapFragment> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPainter::PixmapFragment, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPainter_PixmapFragment() {
  return new QMetaType(QMetaType::fromType<QPainter::PixmapFragment>());
}

//  the QMetaType of QList<QPainter::PixmapFragment>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPainter__PixmapFragment() {
  return new QMetaType(QMetaType::fromType<QList<QPainter::PixmapFragment>>());
}

//  the QMetaSequence of QList<QPainter::PixmapFragment>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPainter__PixmapFragment() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPainter::PixmapFragment>>());
}
