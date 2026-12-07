//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiGles2::PipelineCacheData::~PipelineCacheData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRhiGles217PipelineCacheDataD1Ev(
    QRhiGles2::PipelineCacheData *self) {
  delete self;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#include <QtCore/qbytearray.h>

//  QRhiGles2::PipelineCacheData::PipelineCacheData()
extern "C" Q_DECL_EXPORT
QRhiGles2::PipelineCacheData *ritual_ZN9QRhiGles217PipelineCacheDataC1Ev() {
  return new QRhiGles2::PipelineCacheData();
}

//  QRhiGles2::PipelineCacheData::PipelineCacheData(const
//      QRhiGles2::PipelineCacheData &other)
extern "C" Q_DECL_EXPORT
QRhiGles2::PipelineCacheData *ritual_ZN9QRhiGles217PipelineCacheDataC1ERKS0_(
    const QRhiGles2::PipelineCacheData *other) {
  return new QRhiGles2::PipelineCacheData(*other);
}

//  reads the data member quint32 QRhiGles2::PipelineCacheData::format
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QRhiGles217PipelineCacheData6format(
    QRhiGles2::PipelineCacheData *self) {
  return self->format;
}

//  writes the data member quint32 QRhiGles2::PipelineCacheData::format
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles217PipelineCacheData6format(
    QRhiGles2::PipelineCacheData *self,
    quint32 value) {
  self->format = value;
}

//  reads the data member QByteArray QRhiGles2::PipelineCacheData::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_9QRhiGles217PipelineCacheData4data(
    QRhiGles2::PipelineCacheData *self) {
  return &self->data;
}

//  writes the data member QByteArray QRhiGles2::PipelineCacheData::data
extern "C" Q_DECL_EXPORT
void ritual_set_9QRhiGles217PipelineCacheData4data(
    QRhiGles2::PipelineCacheData *self,
    const QByteArray *value) {
  self->data = *value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QRhiGles2::PipelineCacheData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiGles2_PipelineCacheData() {
  return new QMetaType(QMetaType::fromType<QRhiGles2::PipelineCacheData>());
}

#endif  // QT_CONFIG(opengl)
