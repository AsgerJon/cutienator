//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimporter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsimporter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/QString>
#include <QtCore/QList>

//  QQmlJSImporter::ImportVisitorPrerequisites::ImportVisitorPrerequisites(QQ
//      mlJSScope::Ptr target, QQmlJSLogger *logger, const QString
//      &implicitImportDirectory, const QStringList &qmldirFiles)
extern "C" Q_DECL_EXPORT
QQmlJSImporter::ImportVisitorPrerequisites *ritual_ZN14QQmlJSImporter26ImportVisitorPrerequisitesC1E22QDeferredSharedPointerI11QQmlJSScopeEP12QQmlJSLoggerRK7QStringRK5QListIS6_E(
    const QQmlJSScope::Ptr *target,
    QQmlJSLogger *logger,
    const QString *implicitImportDirectory,
    const QList<QString> *qmldirFiles) {
  return new QQmlJSImporter::ImportVisitorPrerequisites(
      *target,
      logger,
      *implicitImportDirectory,
      *qmldirFiles);
}

//  QQmlJSImporter::ImportVisitorPrerequisites::~ImportVisitorPrerequisites()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSImporter26ImportVisitorPrerequisitesD1Ev(
    QQmlJSImporter::ImportVisitorPrerequisites *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSImporter::ImportVisitorPrerequisites::ImportVisitorPrerequisites(co
//      nst QQmlJSImporter::ImportVisitorPrerequisites &other)
extern "C" Q_DECL_EXPORT
QQmlJSImporter::ImportVisitorPrerequisites *ritual_ZN14QQmlJSImporter26ImportVisitorPrerequisitesC1ERKS0_(
    const QQmlJSImporter::ImportVisitorPrerequisites *other) {
  return new QQmlJSImporter::ImportVisitorPrerequisites(*other);
}

//  reads the data member QQmlJSLogger *
//      QQmlJSImporter::ImportVisitorPrerequisites::m_logger
extern "C" Q_DECL_EXPORT
QQmlJSLogger *ritual_get_14QQmlJSImporter26ImportVisitorPrerequisites8m_logger(
    QQmlJSImporter::ImportVisitorPrerequisites *self) {
  return self->m_logger;
}

//  writes the data member QQmlJSLogger *
//      QQmlJSImporter::ImportVisitorPrerequisites::m_logger
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter26ImportVisitorPrerequisites8m_logger(
    QQmlJSImporter::ImportVisitorPrerequisites *self,
    QQmlJSLogger *value) {
  self->m_logger = value;
}

//  reads the data member QString
//      QQmlJSImporter::ImportVisitorPrerequisites::m_implicitImportDirectory
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlJSImporter26ImportVisitorPrerequisites25m_implicitImportDirectory(
    QQmlJSImporter::ImportVisitorPrerequisites *self) {
  return new QString(self->m_implicitImportDirectory);
}

//  writes the data member QString
//      QQmlJSImporter::ImportVisitorPrerequisites::m_implicitImportDirectory
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter26ImportVisitorPrerequisites25m_implicitImportDirectory(
    QQmlJSImporter::ImportVisitorPrerequisites *self,
    const QString *value) {
  self->m_implicitImportDirectory = *value;
}

//  reads the data member QStringList
//      QQmlJSImporter::ImportVisitorPrerequisites::m_qmldirFiles
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14QQmlJSImporter26ImportVisitorPrerequisites13m_qmldirFiles(
    QQmlJSImporter::ImportVisitorPrerequisites *self) {
  return &self->m_qmldirFiles;
}

//  writes the data member QStringList
//      QQmlJSImporter::ImportVisitorPrerequisites::m_qmldirFiles
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSImporter26ImportVisitorPrerequisites13m_qmldirFiles(
    QQmlJSImporter::ImportVisitorPrerequisites *self,
    const QList<QString> *value) {
  self->m_qmldirFiles = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSImporter::ImportVisitorPrerequisites, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSImporter_ImportVisitorPrerequisites() {
  return new QMetaType(QMetaType::fromType<QQmlJSImporter::ImportVisitorPrerequisites>());
}
