//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qpixmapstyle_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPixmapStylePixmap::~QPixmapStylePixmap()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPixmapStylePixmapD1Ev(QPixmapStylePixmap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpixmap.h>
#include <QtCore/qmargins.h>

//  QPixmapStylePixmap::QPixmapStylePixmap()
extern "C" Q_DECL_EXPORT
QPixmapStylePixmap *ritual_ZN18QPixmapStylePixmapC1Ev() {
  return new QPixmapStylePixmap();
}

//  QPixmapStylePixmap::QPixmapStylePixmap(const QPixmapStylePixmap &other)
extern "C" Q_DECL_EXPORT
QPixmapStylePixmap *ritual_ZN18QPixmapStylePixmapC1ERKS_(
    const QPixmapStylePixmap *other) {
  return new QPixmapStylePixmap(*other);
}

//  reads the data member QPixmap QPixmapStylePixmap::pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_18QPixmapStylePixmap6pixmap(QPixmapStylePixmap *self) {
  return &self->pixmap;
}

//  writes the data member QPixmap QPixmapStylePixmap::pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_18QPixmapStylePixmap6pixmap(
    QPixmapStylePixmap *self,
    const QPixmap *value) {
  self->pixmap = *value;
}

//  reads the data member QMargins QPixmapStylePixmap::margins
extern "C" Q_DECL_EXPORT
QMargins *ritual_get_18QPixmapStylePixmap7margins(QPixmapStylePixmap *self) {
  return &self->margins;
}

//  writes the data member QMargins QPixmapStylePixmap::margins
extern "C" Q_DECL_EXPORT
void ritual_set_18QPixmapStylePixmap7margins(
    QPixmapStylePixmap *self,
    const QMargins *value) {
  self->margins = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>:
//      QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>()
extern "C" Q_DECL_EXPORT
QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *ritual_map_make_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap() {
  return new QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>();
}

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap(
    QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *self,
    QPixmapStyle::ControlPixmap key,
    const QPixmapStylePixmap *value) {
  self->insert(key, *value);
}

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap(
    const QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *self) {
  return self->size();
}

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QPixmapStyle::ControlPixmap ritual_map_key_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap(
    const QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QPixmapStylePixmap *ritual_map_value_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap(
    const QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *self,
    long long index) {
  return new QPixmapStylePixmap(*std::next(self->constBegin(), index));
}

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>: contains(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap(
    const QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *self,
    QPixmapStyle::ControlPixmap key) {
  return self->contains(key);
}

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
QPixmapStylePixmap *ritual_map_get_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap(
    const QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *self,
    QPixmapStyle::ControlPixmap key) {
  return new QPixmapStylePixmap(self->value(key));
}

//  QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap(
    QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPixmapStylePixmap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPixmapStylePixmap() {
  return new QMetaType(QMetaType::fromType<QPixmapStylePixmap>());
}

//  the QMetaType of QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap() {
  return new QMetaType(QMetaType::fromType<QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>>());
}

//  the QMetaAssociation of QHash<QPixmapStyle::ControlPixmap,
//      QPixmapStylePixmap>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QPixmapStyle__ControlPixmap_QPixmapStylePixmap() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QPixmapStyle::ControlPixmap, QPixmapStylePixmap>>());
}
