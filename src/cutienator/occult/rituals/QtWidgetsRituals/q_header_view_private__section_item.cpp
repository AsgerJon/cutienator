//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qheaderview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qheaderview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHeaderViewPrivate::SectionItem::SectionItem()
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::SectionItem *ritual_ZN18QHeaderViewPrivate11SectionItemC1Ev() {
  return new QHeaderViewPrivate::SectionItem();
}

//  QHeaderViewPrivate::SectionItem::SectionItem(int length,
//      QHeaderView::ResizeMode mode)
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::SectionItem *ritual_ZN18QHeaderViewPrivate11SectionItemC1EiN11QHeaderView10ResizeModeE(
    int length,
    QHeaderView::ResizeMode mode) {
  return new QHeaderViewPrivate::SectionItem(length, mode);
}

//  int QHeaderViewPrivate::SectionItem::sectionSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QHeaderViewPrivate11SectionItem11sectionSizeEv(
    const QHeaderViewPrivate::SectionItem *self) {
  return self->sectionSize();
}

//  int QHeaderViewPrivate::SectionItem::calculatedEndPos() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QHeaderViewPrivate11SectionItem16calculatedEndPosEv(
    const QHeaderViewPrivate::SectionItem *self) {
  return self->calculatedEndPos();
}

#if !defined(QT_NO_DATASTREAM)
//  void QHeaderViewPrivate::SectionItem::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QHeaderViewPrivate11SectionItem5writeER11QDataStream(
    const QHeaderViewPrivate::SectionItem *self,
    QDataStream *out) {
  self->write(*out);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QHeaderViewPrivate::SectionItem::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QHeaderViewPrivate11SectionItem4readER11QDataStream(
    QHeaderViewPrivate::SectionItem *self,
    QDataStream *in) {
  self->read(*in);
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QHeaderViewPrivate::SectionItem::~SectionItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QHeaderViewPrivate11SectionItemD1Ev(
    QHeaderViewPrivate::SectionItem *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtCore/qlist.h>

//  QHeaderViewPrivate::SectionItem::SectionItem(const
//      QHeaderViewPrivate::SectionItem &other)
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::SectionItem *ritual_ZN18QHeaderViewPrivate11SectionItemC1ERKS0_(
    const QHeaderViewPrivate::SectionItem *other) {
  return new QHeaderViewPrivate::SectionItem(*other);
}

//  reads the data member uint QHeaderViewPrivate::SectionItem::size
extern "C" Q_DECL_EXPORT
uint ritual_get_18QHeaderViewPrivate11SectionItem4size(
    QHeaderViewPrivate::SectionItem *self) {
  return self->size;
}

//  writes the data member uint QHeaderViewPrivate::SectionItem::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QHeaderViewPrivate11SectionItem4size(
    QHeaderViewPrivate::SectionItem *self,
    uint value) {
  self->size = value;
}

//  reads the data member uint QHeaderViewPrivate::SectionItem::isHidden
extern "C" Q_DECL_EXPORT
uint ritual_get_18QHeaderViewPrivate11SectionItem8isHidden(
    QHeaderViewPrivate::SectionItem *self) {
  return self->isHidden;
}

//  writes the data member uint QHeaderViewPrivate::SectionItem::isHidden
extern "C" Q_DECL_EXPORT
void ritual_set_18QHeaderViewPrivate11SectionItem8isHidden(
    QHeaderViewPrivate::SectionItem *self,
    uint value) {
  self->isHidden = value;
}

//  reads the data member uint QHeaderViewPrivate::SectionItem::resizeMode
extern "C" Q_DECL_EXPORT
uint ritual_get_18QHeaderViewPrivate11SectionItem10resizeMode(
    QHeaderViewPrivate::SectionItem *self) {
  return self->resizeMode;
}

//  writes the data member uint QHeaderViewPrivate::SectionItem::resizeMode
extern "C" Q_DECL_EXPORT
void ritual_set_18QHeaderViewPrivate11SectionItem10resizeMode(
    QHeaderViewPrivate::SectionItem *self,
    uint value) {
  self->resizeMode = value;
}

//  reads the data member uint
//      QHeaderViewPrivate::SectionItem::currentlyUnusedPadding
extern "C" Q_DECL_EXPORT
uint ritual_get_18QHeaderViewPrivate11SectionItem22currentlyUnusedPadding(
    QHeaderViewPrivate::SectionItem *self) {
  return self->currentlyUnusedPadding;
}

//  writes the data member uint
//      QHeaderViewPrivate::SectionItem::currentlyUnusedPadding
extern "C" Q_DECL_EXPORT
void ritual_set_18QHeaderViewPrivate11SectionItem22currentlyUnusedPadding(
    QHeaderViewPrivate::SectionItem *self,
    uint value) {
  self->currentlyUnusedPadding = value;
}

//  QList<QHeaderViewPrivate::SectionItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QHeaderViewPrivate::SectionItem> *ritual_list_make_QHeaderViewPrivate__SectionItem() {
  return new QList<QHeaderViewPrivate::SectionItem>();
}

//  void QList<QHeaderViewPrivate::SectionItem>::append(const
//      QHeaderViewPrivate::SectionItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHeaderViewPrivate__SectionItem(
    QList<QHeaderViewPrivate::SectionItem> *self,
    const QHeaderViewPrivate::SectionItem *element) {
  self->append(*element);
}

//  qsizetype QList<QHeaderViewPrivate::SectionItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHeaderViewPrivate__SectionItem(
    const QList<QHeaderViewPrivate::SectionItem> *self) {
  return self->size();
}

//  const QHeaderViewPrivate::SectionItem
//      &QList<QHeaderViewPrivate::SectionItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHeaderViewPrivate::SectionItem *ritual_list_at_QHeaderViewPrivate__SectionItem(
    const QList<QHeaderViewPrivate::SectionItem> *self,
    long long index) {
  return new QHeaderViewPrivate::SectionItem(self->at(index));
}

//  QList<QHeaderViewPrivate::SectionItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHeaderViewPrivate__SectionItem(
    QList<QHeaderViewPrivate::SectionItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  the QMetaType of QHeaderViewPrivate::SectionItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHeaderViewPrivate_SectionItem() {
  return new QMetaType(QMetaType::fromType<QHeaderViewPrivate::SectionItem>());
}

//  the QMetaType of QList<QHeaderViewPrivate::SectionItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHeaderViewPrivate__SectionItem() {
  return new QMetaType(QMetaType::fromType<QList<QHeaderViewPrivate::SectionItem>>());
}

//  the QMetaSequence of QList<QHeaderViewPrivate::SectionItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHeaderViewPrivate__SectionItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHeaderViewPrivate::SectionItem>>());
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)
