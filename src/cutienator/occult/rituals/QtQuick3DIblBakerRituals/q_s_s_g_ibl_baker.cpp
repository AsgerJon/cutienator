//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DIblBaker/6.12.0/QtQuick3DIblBaker/private/qssgiblbaker_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQuick3DIblBaker/QtQuick3DIblBaker>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DIblBaker/private/qssgiblbaker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qdir.h>
#include <QtCore/qlist.h>

//  const QStringList QSSGIblBaker::inputExtensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK12QSSGIblBaker15inputExtensionsEv(
    const QSSGIblBaker *self) {
  return new QList<QString>(self->inputExtensions());
}

//  const QString QSSGIblBaker::outputExtension() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QSSGIblBaker15outputExtensionEv(
    const QSSGIblBaker *self) {
  return new QString(self->outputExtension());
}

//  const QString QSSGIblBaker::import(const QString &sourceFile, const QDir
//      &savePath, QStringList *generatedFiles)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QSSGIblBaker6importERK7QStringRK4QDirP5QListIS0_E(
    QSSGIblBaker *self,
    const QString *sourceFile,
    const QDir *savePath,
    QStringList *generatedFiles) {
  return new QString(self->import(*sourceFile, *savePath, generatedFiles));
}

//  QSSGIblBaker::~QSSGIblBaker()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSSGIblBakerD1Ev(QSSGIblBaker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGIblBaker::QSSGIblBaker()
extern "C" Q_DECL_EXPORT
QSSGIblBaker *ritual_ZN12QSSGIblBakerC1Ev() {
  return new QSSGIblBaker();
}

//  QSSGIblBaker::QSSGIblBaker(const QSSGIblBaker &other)
extern "C" Q_DECL_EXPORT
QSSGIblBaker *ritual_ZN12QSSGIblBakerC1ERKS_(const QSSGIblBaker *other) {
  return new QSSGIblBaker(*other);
}

//  reads the data member QStringList QSSGIblBaker::m_generatedFiles
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_12QSSGIblBaker16m_generatedFiles(
    QSSGIblBaker *self) {
  return &self->m_generatedFiles;
}

//  writes the data member QStringList QSSGIblBaker::m_generatedFiles
extern "C" Q_DECL_EXPORT
void ritual_set_12QSSGIblBaker16m_generatedFiles(
    QSSGIblBaker *self,
    const QList<QString> *value) {
  self->m_generatedFiles = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGIblBaker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGIblBaker() {
  return new QMetaType(QMetaType::fromType<QSSGIblBaker>());
}
