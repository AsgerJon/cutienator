//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbustraytypes_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdbustraytypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QXdgDBusImageStruct::QXdgDBusImageStruct()
extern "C" Q_DECL_EXPORT
QXdgDBusImageStruct *ritual_ZN19QXdgDBusImageStructC1Ev() {
  return new QXdgDBusImageStruct();
}

//  QXdgDBusImageStruct::QXdgDBusImageStruct(int w, int h)
extern "C" Q_DECL_EXPORT
QXdgDBusImageStruct *ritual_ZN19QXdgDBusImageStructC1Eii(int w, int h) {
  return new QXdgDBusImageStruct(w, h);
}

//  QXdgDBusImageStruct::~QXdgDBusImageStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QXdgDBusImageStructD1Ev(QXdgDBusImageStruct *self) {
  delete self;
}

//  QList<QXdgDBusImageStruct>::QList()
extern "C" Q_DECL_EXPORT
QList<QXdgDBusImageStruct> *ritual_list_make_QXdgDBusImageStruct() {
  return new QList<QXdgDBusImageStruct>();
}

//  void QList<QXdgDBusImageStruct>::append(const QXdgDBusImageStruct &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QXdgDBusImageStruct(
    QList<QXdgDBusImageStruct> *self,
    const QXdgDBusImageStruct *element) {
  self->append(*element);
}

//  qsizetype QList<QXdgDBusImageStruct>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QXdgDBusImageStruct(
    const QList<QXdgDBusImageStruct> *self) {
  return self->size();
}

//  const QXdgDBusImageStruct &QList<QXdgDBusImageStruct>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QXdgDBusImageStruct *ritual_list_at_QXdgDBusImageStruct(
    const QList<QXdgDBusImageStruct> *self,
    long long index) {
  return new QXdgDBusImageStruct(self->at(index));
}

//  QList<QXdgDBusImageStruct>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QXdgDBusImageStruct(QList<QXdgDBusImageStruct> *self) {
  delete self;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtCore/qbytearray.h>

//  QXdgDBusImageStruct::QXdgDBusImageStruct(const QXdgDBusImageStruct
//      &other)
extern "C" Q_DECL_EXPORT
QXdgDBusImageStruct *ritual_ZN19QXdgDBusImageStructC1ERKS_(
    const QXdgDBusImageStruct *other) {
  return new QXdgDBusImageStruct(*other);
}

//  reads the data member int QXdgDBusImageStruct::width
extern "C" Q_DECL_EXPORT
int ritual_get_19QXdgDBusImageStruct5width(QXdgDBusImageStruct *self) {
  return self->width;
}

//  writes the data member int QXdgDBusImageStruct::width
extern "C" Q_DECL_EXPORT
void ritual_set_19QXdgDBusImageStruct5width(
    QXdgDBusImageStruct *self,
    int value) {
  self->width = value;
}

//  reads the data member int QXdgDBusImageStruct::height
extern "C" Q_DECL_EXPORT
int ritual_get_19QXdgDBusImageStruct6height(QXdgDBusImageStruct *self) {
  return self->height;
}

//  writes the data member int QXdgDBusImageStruct::height
extern "C" Q_DECL_EXPORT
void ritual_set_19QXdgDBusImageStruct6height(
    QXdgDBusImageStruct *self,
    int value) {
  self->height = value;
}

//  reads the data member QByteArray QXdgDBusImageStruct::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QXdgDBusImageStruct4data(
    QXdgDBusImageStruct *self) {
  return &self->data;
}

//  writes the data member QByteArray QXdgDBusImageStruct::data
extern "C" Q_DECL_EXPORT
void ritual_set_19QXdgDBusImageStruct4data(
    QXdgDBusImageStruct *self,
    const QByteArray *value) {
  self->data = *value;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)

//  the QMetaType of QXdgDBusImageStruct, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXdgDBusImageStruct() {
  return new QMetaType(QMetaType::fromType<QXdgDBusImageStruct>());
}

//  the QMetaType of QList<QXdgDBusImageStruct>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QXdgDBusImageStruct() {
  return new QMetaType(QMetaType::fromType<QList<QXdgDBusImageStruct>>());
}

//  the QMetaSequence of QList<QXdgDBusImageStruct>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QXdgDBusImageStruct() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QXdgDBusImageStruct>>());
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
