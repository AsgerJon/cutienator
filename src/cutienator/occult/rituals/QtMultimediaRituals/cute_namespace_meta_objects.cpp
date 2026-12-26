//  Written by hand on 2026-12-06: the meta-object moc wrote for each
//  namespace of QtMultimedia that Qt marks Q_NAMESPACE and cutienator has a
//  namespace object for ('QtVideo'), as RitualGenerator's MetaTypeExpert
//  writes it for a class Qt marks Q_GADGET. No ritual file of a class holds
//  these: a namespace has none. QMetaEnum.fromType and
//  QMetaObject.staticMetaObject stand on them.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtCore/qobjectdefs.h>
#include <QtMultimedia/qtvideo.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#include <QtMultimedia/qaudio.h>

//  the meta-object moc wrote for the namespace QtVideo
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtVideo() {
  return &QtVideo::staticMetaObject;
}

//  the QMetaType of QAudio::Error,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudio_Error() {
  return new QMetaType(QMetaType::fromType<QAudio::Error>());
}

//  the QMetaType of QAudio::State,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudio_State() {
  return new QMetaType(QMetaType::fromType<QAudio::State>());
}

//  the QMetaType of QAudio::VolumeScale,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudio_VolumeScale() {
  return new QMetaType(QMetaType::fromType<QAudio::VolumeScale>());
}

