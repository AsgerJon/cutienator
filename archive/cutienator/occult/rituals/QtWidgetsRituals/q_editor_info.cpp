//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qabstractitemview_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qabstractitemview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QEditorInfo::QEditorInfo(QWidget *e, bool s)
extern "C" Q_DECL_EXPORT
QEditorInfo *ritual_ZN11QEditorInfoC1EP7QWidgetb(QWidget *e, bool s) {
  return new QEditorInfo(e, s);
}

//  QEditorInfo::QEditorInfo()
extern "C" Q_DECL_EXPORT
QEditorInfo *ritual_ZN11QEditorInfoC1Ev() {
  return new QEditorInfo();
}

//  QEditorInfo::~QEditorInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QEditorInfoD1Ev(QEditorInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  QEditorInfo::QEditorInfo(const QEditorInfo &other)
extern "C" Q_DECL_EXPORT
QEditorInfo *ritual_ZN11QEditorInfoC1ERKS_(const QEditorInfo *other) {
  return new QEditorInfo(*other);
}

//  reads the data member bool QEditorInfo::isStatic
extern "C" Q_DECL_EXPORT
bool ritual_get_11QEditorInfo8isStatic(QEditorInfo *self) {
  return self->isStatic;
}

//  writes the data member bool QEditorInfo::isStatic
extern "C" Q_DECL_EXPORT
void ritual_set_11QEditorInfo8isStatic(QEditorInfo *self, bool value) {
  self->isStatic = value;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  QHash<QPersistentModelIndex, QEditorInfo>: QHash<QPersistentModelIndex,
//      QEditorInfo>()
extern "C" Q_DECL_EXPORT
QHash<QPersistentModelIndex, QEditorInfo> *ritual_map_make_QHash_QPersistentModelIndex_QEditorInfo() {
  return new QHash<QPersistentModelIndex, QEditorInfo>();
}

//  QHash<QPersistentModelIndex, QEditorInfo>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QPersistentModelIndex_QEditorInfo(
    QHash<QPersistentModelIndex, QEditorInfo> *self,
    const QPersistentModelIndex *key,
    const QEditorInfo *value) {
  self->insert(*key, *value);
}

//  QHash<QPersistentModelIndex, QEditorInfo>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QPersistentModelIndex_QEditorInfo(
    const QHash<QPersistentModelIndex, QEditorInfo> *self) {
  return self->size();
}

//  QHash<QPersistentModelIndex, QEditorInfo>: the key at a place
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_map_key_QHash_QPersistentModelIndex_QEditorInfo(
    const QHash<QPersistentModelIndex, QEditorInfo> *self,
    long long index) {
  return new QPersistentModelIndex(*std::next(self->keyBegin(), index));
}

//  QHash<QPersistentModelIndex, QEditorInfo>: the value at a place
extern "C" Q_DECL_EXPORT
QEditorInfo *ritual_map_value_QHash_QPersistentModelIndex_QEditorInfo(
    const QHash<QPersistentModelIndex, QEditorInfo> *self,
    long long index) {
  return new QEditorInfo(*std::next(self->constBegin(), index));
}

//  QHash<QPersistentModelIndex, QEditorInfo>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QPersistentModelIndex_QEditorInfo(
    const QHash<QPersistentModelIndex, QEditorInfo> *self,
    const QPersistentModelIndex *key) {
  return self->contains(*key);
}

//  QHash<QPersistentModelIndex, QEditorInfo>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QEditorInfo *ritual_map_get_QHash_QPersistentModelIndex_QEditorInfo(
    const QHash<QPersistentModelIndex, QEditorInfo> *self,
    const QPersistentModelIndex *key) {
  return new QEditorInfo(self->value(*key));
}

//  QHash<QPersistentModelIndex, QEditorInfo>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QPersistentModelIndex_QEditorInfo(
    QHash<QPersistentModelIndex, QEditorInfo> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  reads the data member QPointer<QWidget> QEditorInfo::widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_11QEditorInfo6widget(QEditorInfo *self) {
  return (self->widget).data();
}

//  writes the data member QPointer<QWidget> QEditorInfo::widget
extern "C" Q_DECL_EXPORT
void ritual_set_11QEditorInfo6widget(QEditorInfo *self, QWidget *value) {
  self->widget = QPointer<QWidget>(value);
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  the QMetaType of QEditorInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEditorInfo() {
  return new QMetaType(QMetaType::fromType<QEditorInfo>());
}

//  the QMetaType of QHash<QPersistentModelIndex, QEditorInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QPersistentModelIndex_QEditorInfo() {
  return new QMetaType(QMetaType::fromType<QHash<QPersistentModelIndex, QEditorInfo>>());
}

//  the QMetaAssociation of QHash<QPersistentModelIndex, QEditorInfo>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QPersistentModelIndex_QEditorInfo() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QPersistentModelIndex, QEditorInfo>>());
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)
