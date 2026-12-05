//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qpixmapstyle_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPixmapStyleDescriptor::~QPixmapStyleDescriptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QPixmapStyleDescriptorD1Ev(QPixmapStyleDescriptor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qmargins.h>
#include <QtWidgets/qdrawutil.h>

//  QPixmapStyleDescriptor::QPixmapStyleDescriptor()
extern "C" Q_DECL_EXPORT
QPixmapStyleDescriptor *ritual_ZN22QPixmapStyleDescriptorC1Ev() {
  return new QPixmapStyleDescriptor();
}

//  QPixmapStyleDescriptor::QPixmapStyleDescriptor(const
//      QPixmapStyleDescriptor &other)
extern "C" Q_DECL_EXPORT
QPixmapStyleDescriptor *ritual_ZN22QPixmapStyleDescriptorC1ERKS_(
    const QPixmapStyleDescriptor *other) {
  return new QPixmapStyleDescriptor(*other);
}

//  reads the data member QString QPixmapStyleDescriptor::fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QPixmapStyleDescriptor8fileName(
    QPixmapStyleDescriptor *self) {
  return new QString(self->fileName);
}

//  writes the data member QString QPixmapStyleDescriptor::fileName
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapStyleDescriptor8fileName(
    QPixmapStyleDescriptor *self,
    const QString *value) {
  self->fileName = *value;
}

//  reads the data member QSize QPixmapStyleDescriptor::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QPixmapStyleDescriptor4size(
    QPixmapStyleDescriptor *self) {
  return &self->size;
}

//  writes the data member QSize QPixmapStyleDescriptor::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapStyleDescriptor4size(
    QPixmapStyleDescriptor *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member QMargins QPixmapStyleDescriptor::margins
extern "C" Q_DECL_EXPORT
QMargins *ritual_get_22QPixmapStyleDescriptor7margins(
    QPixmapStyleDescriptor *self) {
  return &self->margins;
}

//  writes the data member QMargins QPixmapStyleDescriptor::margins
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapStyleDescriptor7margins(
    QPixmapStyleDescriptor *self,
    const QMargins *value) {
  self->margins = *value;
}

//  reads the data member QTileRules QPixmapStyleDescriptor::tileRules
extern "C" Q_DECL_EXPORT
QTileRules *ritual_get_22QPixmapStyleDescriptor9tileRules(
    QPixmapStyleDescriptor *self) {
  return &self->tileRules;
}

//  writes the data member QTileRules QPixmapStyleDescriptor::tileRules
extern "C" Q_DECL_EXPORT
void ritual_set_22QPixmapStyleDescriptor9tileRules(
    QPixmapStyleDescriptor *self,
    const QTileRules *value) {
  self->tileRules = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>:
//      QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>()
extern "C" Q_DECL_EXPORT
QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *ritual_map_make_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor() {
  return new QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>();
}

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>:
//      insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor(
    QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *self,
    QPixmapStyle::ControlDescriptor key,
    const QPixmapStyleDescriptor *value) {
  self->insert(key, *value);
}

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>: size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor(
    const QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *self) {
  return self->size();
}

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>: the key
//      at a place
extern "C" Q_DECL_EXPORT
QPixmapStyle::ControlDescriptor ritual_map_key_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor(
    const QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>: the value
//      at a place
extern "C" Q_DECL_EXPORT
QPixmapStyleDescriptor *ritual_map_value_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor(
    const QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *self,
    long long index) {
  return new QPixmapStyleDescriptor(*std::next(self->constBegin(), index));
}

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>:
//      contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor(
    const QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *self,
    QPixmapStyle::ControlDescriptor key) {
  return self->contains(key);
}

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>:
//      value(const Key &key) const
extern "C" Q_DECL_EXPORT
QPixmapStyleDescriptor *ritual_map_get_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor(
    const QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *self,
    QPixmapStyle::ControlDescriptor key) {
  return new QPixmapStyleDescriptor(self->value(key));
}

//  QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QPixmapStyle__ControlDescriptor_QPixmapStyleDescriptor(
    QHash<QPixmapStyle::ControlDescriptor, QPixmapStyleDescriptor> *self) {
  delete self;
}
