//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_style_options_start, written by hand on 2026-12-22 (the
//  ledger's P205) and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qtransform.h>

//  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem()
extern "C" Q_DECL_EXPORT
QStyleOptionGraphicsItem *ritual_ZN24QStyleOptionGraphicsItemC1Ev() {
  return new QStyleOptionGraphicsItem();
}

//  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(const
//      QStyleOptionGraphicsItem &other)
extern "C" Q_DECL_EXPORT
QStyleOptionGraphicsItem *ritual_ZN24QStyleOptionGraphicsItemC1ERKS_(
    const QStyleOptionGraphicsItem *other) {
  return new QStyleOptionGraphicsItem(*other);
}

//  QStyleOptionGraphicsItem &QStyleOptionGraphicsItem::operator=(const
//      QStyleOptionGraphicsItem &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionGraphicsItem *ritual_ZN24QStyleOptionGraphicsItemaSERKS_(
    QStyleOptionGraphicsItem *self,
    const QStyleOptionGraphicsItem *a0) {
  return &(self->operator=(*a0));
}

//  qreal QStyleOptionGraphicsItem::levelOfDetailFromTransform(const
//      QTransform &worldTransform)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN24QStyleOptionGraphicsItem26levelOfDetailFromTransformERK10QTransform(
    const QTransform *worldTransform) {
  return QStyleOptionGraphicsItem::levelOfDetailFromTransform(
      *worldTransform);
}

//  QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionGraphicsItem *ritual_ZN24QStyleOptionGraphicsItemC1Ei(
    int version) {
  return new QStyleOptionGraphicsItem(version);
}

//  QStyleOptionGraphicsItem::~QStyleOptionGraphicsItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QStyleOptionGraphicsItemD1Ev(
    QStyleOptionGraphicsItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  reads the data member QRectF QStyleOptionGraphicsItem::exposedRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_24QStyleOptionGraphicsItem11exposedRect(
    QStyleOptionGraphicsItem *self) {
  return &self->exposedRect;
}

//  writes the data member QRectF QStyleOptionGraphicsItem::exposedRect
extern "C" Q_DECL_EXPORT
void ritual_set_24QStyleOptionGraphicsItem11exposedRect(
    QStyleOptionGraphicsItem *self,
    const QRectF *value) {
  self->exposedRect = *value;
}

//  QList<QStyleOptionGraphicsItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QStyleOptionGraphicsItem> *ritual_list_make_QStyleOptionGraphicsItem() {
  return new QList<QStyleOptionGraphicsItem>();
}

//  void QList<QStyleOptionGraphicsItem>::append(const
//      QStyleOptionGraphicsItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QStyleOptionGraphicsItem(
    QList<QStyleOptionGraphicsItem> *self,
    const QStyleOptionGraphicsItem *element) {
  self->append(*element);
}

//  qsizetype QList<QStyleOptionGraphicsItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QStyleOptionGraphicsItem(
    const QList<QStyleOptionGraphicsItem> *self) {
  return self->size();
}

//  const QStyleOptionGraphicsItem
//      &QList<QStyleOptionGraphicsItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QStyleOptionGraphicsItem *ritual_list_at_QStyleOptionGraphicsItem(
    const QList<QStyleOptionGraphicsItem> *self,
    long long index) {
  return new QStyleOptionGraphicsItem(self->at(index));
}

//  where the options of a list begin, one after the other, as
//      'const QStyleOptionGraphicsItem options[]' of
//      QGraphicsView::drawItems has them; no address for an empty list
extern "C" Q_DECL_EXPORT
const QStyleOptionGraphicsItem *ritual_cute_style_options_start(
    const QList<QStyleOptionGraphicsItem> *self) {
  return self->constData();
}

//  QList<QStyleOptionGraphicsItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QStyleOptionGraphicsItem(
    QList<QStyleOptionGraphicsItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionGraphicsItem, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionGraphicsItem() {
  return new QMetaType(QMetaType::fromType<QStyleOptionGraphicsItem>());
}

//  the QMetaType of QList<QStyleOptionGraphicsItem>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QStyleOptionGraphicsItem() {
  return new QMetaType(QMetaType::fromType<QList<QStyleOptionGraphicsItem>>());
}

//  the QMetaSequence of QList<QStyleOptionGraphicsItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QStyleOptionGraphicsItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QStyleOptionGraphicsItem>>());
}
