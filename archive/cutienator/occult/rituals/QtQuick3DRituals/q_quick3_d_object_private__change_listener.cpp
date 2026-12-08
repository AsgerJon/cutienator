//  Written by hand on 2026-11-25 from
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dobject_p.h, Qt 6.12.0,
//  from Qt's source. Kept as it is when the generator runs again.
//  Qt's library offers nothing of this class by name: only its
//  inline functions are called.
//  Not written: the constructor taking the listener alone, for the
//  compiler finds it ambiguous with the one that also takes the
//  types; that one is written, with both arguments.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DObjectPrivate::ChangeListener::ChangeListener(
//      QQuick3DObjectChangeListener *l, ChangeTypes t = {})
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::ChangeListener *ritual_ZN21QQuick3DObjectPrivate14ChangeListenerC1EP28QQuick3DObjectChangeListener6QFlagsINS_10ChangeTypeEE(
    QQuick3DObjectChangeListener *l,
    int t) {
  return new QQuick3DObjectPrivate::ChangeListener(
      l, QQuick3DObjectPrivate::ChangeTypes::fromInt(t));
}

//  bool QQuick3DObjectPrivate::ChangeListener::operator==(
//      const ChangeListener &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuick3DObjectPrivate14ChangeListenereqERKS0_(
    const QQuick3DObjectPrivate::ChangeListener *self,
    const QQuick3DObjectPrivate::ChangeListener *other) {
  return self->operator==(*other);
}

//  QQuick3DObjectPrivate::ChangeListener::~ChangeListener()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate14ChangeListenerD1Ev(
    QQuick3DObjectPrivate::ChangeListener *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuick3DObjectPrivate::ChangeListener::ChangeListener(const
//      QQuick3DObjectPrivate::ChangeListener &other)
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::ChangeListener *ritual_ZN21QQuick3DObjectPrivate14ChangeListenerC1ERKS0_(
    const QQuick3DObjectPrivate::ChangeListener *other) {
  return new QQuick3DObjectPrivate::ChangeListener(*other);
}

//  reads the data member QQuick3DObjectChangeListener *
//      QQuick3DObjectPrivate::ChangeListener::listener
extern "C" Q_DECL_EXPORT
QQuick3DObjectChangeListener *ritual_get_21QQuick3DObjectPrivate14ChangeListener8listener(
    QQuick3DObjectPrivate::ChangeListener *self) {
  return self->listener;
}

//  writes the data member QQuick3DObjectChangeListener *
//      QQuick3DObjectPrivate::ChangeListener::listener
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate14ChangeListener8listener(
    QQuick3DObjectPrivate::ChangeListener *self,
    QQuick3DObjectChangeListener *value) {
  self->listener = value;
}

//  reads the data member ChangeTypes
//      QQuick3DObjectPrivate::ChangeListener::types
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DObjectPrivate14ChangeListener5types(
    QQuick3DObjectPrivate::ChangeListener *self) {
  return static_cast<int>(self->types.toInt());
}

//  writes the data member ChangeTypes
//      QQuick3DObjectPrivate::ChangeListener::types
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate14ChangeListener5types(
    QQuick3DObjectPrivate::ChangeListener *self,
    int value) {
  self->types = QFlags<QQuick3DObjectPrivate::ChangeType>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QQuick3DObjectPrivate::ChangeListener>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuick3DObjectPrivate::ChangeListener> *ritual_list_make_QQuick3DObjectPrivate__ChangeListener() {
  return new QList<QQuick3DObjectPrivate::ChangeListener>();
}

//  void QList<QQuick3DObjectPrivate::ChangeListener>::append(const
//      QQuick3DObjectPrivate::ChangeListener &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuick3DObjectPrivate__ChangeListener(
    QList<QQuick3DObjectPrivate::ChangeListener> *self,
    const QQuick3DObjectPrivate::ChangeListener *element) {
  self->append(*element);
}

//  qsizetype QList<QQuick3DObjectPrivate::ChangeListener>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuick3DObjectPrivate__ChangeListener(
    const QList<QQuick3DObjectPrivate::ChangeListener> *self) {
  return self->size();
}

//  const QQuick3DObjectPrivate::ChangeListener
//      &QList<QQuick3DObjectPrivate::ChangeListener>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::ChangeListener *ritual_list_at_QQuick3DObjectPrivate__ChangeListener(
    const QList<QQuick3DObjectPrivate::ChangeListener> *self,
    long long index) {
  return new QQuick3DObjectPrivate::ChangeListener(self->at(index));
}

//  QList<QQuick3DObjectPrivate::ChangeListener>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuick3DObjectPrivate__ChangeListener(
    QList<QQuick3DObjectPrivate::ChangeListener> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DObjectPrivate::ChangeListener, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DObjectPrivate_ChangeListener() {
  return new QMetaType(QMetaType::fromType<QQuick3DObjectPrivate::ChangeListener>());
}

//  the QMetaType of QList<QQuick3DObjectPrivate::ChangeListener>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuick3DObjectPrivate__ChangeListener() {
  return new QMetaType(QMetaType::fromType<QList<QQuick3DObjectPrivate::ChangeListener>>());
}

//  the QMetaSequence of QList<QQuick3DObjectPrivate::ChangeListener>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuick3DObjectPrivate__ChangeListener() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuick3DObjectPrivate::ChangeListener>>());
}
