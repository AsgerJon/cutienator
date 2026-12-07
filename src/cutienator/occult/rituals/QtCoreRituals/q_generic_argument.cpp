//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#include <QtCore/qobjectdefs.h>

//  QGenericArgument::QGenericArgument(const char *aName, const void *aData)
extern "C" Q_DECL_EXPORT
QGenericArgument *ritual_ZN16QGenericArgumentC1EPKcPKv(
    const char *aName,
    const void *aData) {
  return new QGenericArgument(aName, aData);
}

//  void *QGenericArgument::data() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK16QGenericArgument4dataEv(const QGenericArgument *self) {
  return self->data();
}

//  const char *QGenericArgument::name() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK16QGenericArgument4nameEv(
    const QGenericArgument *self) {
  return self->name();
}

//  QGenericArgument::~QGenericArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGenericArgumentD1Ev(QGenericArgument *self) {
  delete self;
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  QGenericArgument::QGenericArgument(const QGenericArgument &other)
extern "C" Q_DECL_EXPORT
QGenericArgument *ritual_ZN16QGenericArgumentC1ERKS_(
    const QGenericArgument *other) {
  return new QGenericArgument(*other);
}

//  reads the data member const void * QGenericArgument::_data
extern "C" Q_DECL_EXPORT
const void *ritual_get_16QGenericArgument5_data(QGenericArgument *self) {
  return self->_data;
}

//  writes the data member const void * QGenericArgument::_data
extern "C" Q_DECL_EXPORT
void ritual_set_16QGenericArgument5_data(
    QGenericArgument *self,
    const void *value) {
  self->_data = value;
}

//  reads the data member const char * QGenericArgument::_name
extern "C" Q_DECL_EXPORT
const char *ritual_get_16QGenericArgument5_name(QGenericArgument *self) {
  return self->_name;
}

//  writes the data member const char * QGenericArgument::_name
extern "C" Q_DECL_EXPORT
void ritual_set_16QGenericArgument5_name(
    QGenericArgument *self,
    const char *value) {
  self->_name = value;
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  the QMetaType of QGenericArgument, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGenericArgument() {
  return new QMetaType(QMetaType::fromType<QGenericArgument>());
}

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
