//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderloadedtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/QSharedPointer>
#include <QtCore/QIODevice>
#include <QtCore/QString>

//  QSharedPointer<QIODevice> QSSGInputUtil::getStreamForFile(const QString
//      &inPath, bool inQuiet, QString *outPath)
extern "C" Q_DECL_EXPORT
QSharedPointer<QIODevice> *ritual_ZN13QSSGInputUtil16getStreamForFileERK7QStringbPS0_(
    const QString *inPath,
    bool inQuiet,
    QString *outPath) {
  return new QSharedPointer<QIODevice>(
      QSSGInputUtil::getStreamForFile(
          *inPath,
          inQuiet,
          outPath));
}

//  QSharedPointer<QIODevice> QSSGInputUtil::getStreamForTextureFile(const
//      QString &inPath, bool inQuiet, QString *outPath, FileType
//      *outFileType)
extern "C" Q_DECL_EXPORT
QSharedPointer<QIODevice> *ritual_ZN13QSSGInputUtil23getStreamForTextureFileERK7QStringbPS0_PNS_8FileTypeE(
    const QString *inPath,
    bool inQuiet,
    QString *outPath,
    QSSGInputUtil::FileType *outFileType) {
  return new QSharedPointer<QIODevice>(
      QSSGInputUtil::getStreamForTextureFile(
          *inPath,
          inQuiet,
          outPath,
          outFileType));
}

//  QSSGInputUtil::~QSSGInputUtil()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGInputUtilD1Ev(QSSGInputUtil *self) {
  delete self;
}

//  a QSharedPointer<QIODevice> a ritual of QSSGInputUtil gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGInputUtil__QSharedPointer_QIODevice(
    QSharedPointer<QIODevice> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGInputUtil::QSSGInputUtil()
extern "C" Q_DECL_EXPORT
QSSGInputUtil *ritual_ZN13QSSGInputUtilC1Ev() {
  return new QSSGInputUtil();
}

//  QSSGInputUtil::QSSGInputUtil(const QSSGInputUtil &other)
extern "C" Q_DECL_EXPORT
QSSGInputUtil *ritual_ZN13QSSGInputUtilC1ERKS_(const QSSGInputUtil *other) {
  return new QSSGInputUtil(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qiodevice.h>

//  a QSharedPointer<QIODevice> Python holds (get)
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_QSSGInputUtil__qsp_QIODevice(
    QSharedPointer<QIODevice> *self) {
  return self->get();
}

//  a QSharedPointer<QIODevice> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QIODevice> *ritual_share_QSSGInputUtil__qsp_QIODevice(
    QIODevice *self) {
  return new QSharedPointer<QIODevice>(self);
}

//  a QSharedPointer<QIODevice> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGInputUtil__qsp_QIODevice(
    QSharedPointer<QIODevice> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGInputUtil, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGInputUtil() {
  return new QMetaType(QMetaType::fromType<QSSGInputUtil>());
}
