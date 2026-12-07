//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmltypeloaderqmldircontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloaderqmldircontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/qqmlerror.h>
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmltypeloaderqmldircontent_p.h>
#include <QtQml/private/qqmlsourcecoordinate_p.h>
#include <QtQml/qqmlerror.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/qml/qqmltypeloaderqmldircontent.cpp, line 26, as _ZN27QQmlTypeLoaderQmldirContent10setContentERK7QStringS2_
inline void QQmlTypeLoaderQmldirContent::setContent(const QString &location, const QString &content)
{
    Q_ASSERT(!m_hasContent);
    m_hasContent = true;
    m_location = location;
    m_parser.parse(content);
    m_parser.disambiguateFileSelectors();
}

//  from ../qtdeclarative/src/qml/qml/qqmltypeloaderqmldircontent.cpp, line 35, as _ZN27QQmlTypeLoaderQmldirContent8setErrorERK9QQmlError
inline void QQmlTypeLoaderQmldirContent::setError(const QQmlError &error)
{
    QQmlJS::DiagnosticMessage parseError;
    parseError.loc.startLine = error.line();
    parseError.loc.startColumn = error.column();
    parseError.message = error.description();
    m_parser.setError(parseError);
}

//  from ../qtdeclarative/src/qml/qml/qqmltypeloaderqmldircontent.cpp, line 11, as _ZNK27QQmlTypeLoaderQmldirContent6errorsERK7QStringRK4QUrl
inline QList<QQmlError> QQmlTypeLoaderQmldirContent::errors(const QString &uri, const QUrl &url) const
{
    QList<QQmlError> errors;
    const auto parseErrors = m_parser.errors(uri);
    for (const auto &parseError : parseErrors) {
        QQmlError error;
        error.setUrl(url);
        error.setLine(qmlConvertSourceCoordinate<quint32, int>(parseError.loc.startLine));
        error.setColumn(qmlConvertSourceCoordinate<quint32, int>(parseError.loc.startColumn));
        error.setDescription(parseError.message);
        errors.append(error);
    }
    return errors;
}
//  -----------------------------------------------------------------------

//  void QQmlTypeLoaderQmldirContent::setContent(const QString &location,
//      const QString &content)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlTypeLoaderQmldirContent10setContentERK7QStringS2_(
    QQmlTypeLoaderQmldirContent *self,
    const QString *location,
    const QString *content) {
  self->setContent(*location, *content);
}

//  void QQmlTypeLoaderQmldirContent::setError(const QQmlError &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlTypeLoaderQmldirContent8setErrorERK9QQmlError(
    QQmlTypeLoaderQmldirContent *self,
    const QQmlError *a0) {
  self->setError(*a0);
}

//  QQmlTypeLoaderQmldirContent::QQmlTypeLoaderQmldirContent()
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderQmldirContent *ritual_ZN27QQmlTypeLoaderQmldirContentC1Ev() {
  return new QQmlTypeLoaderQmldirContent();
}

//  QQmlTypeLoaderQmldirContent::QQmlTypeLoaderQmldirContent(const
//      QQmlTypeLoaderQmldirContent &a0)
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderQmldirContent *ritual_ZN27QQmlTypeLoaderQmldirContentC1ERKS_(
    const QQmlTypeLoaderQmldirContent *a0) {
  return new QQmlTypeLoaderQmldirContent(*a0);
}

//  QQmlTypeLoaderQmldirContent &QQmlTypeLoaderQmldirContent::operator=(const
//      QQmlTypeLoaderQmldirContent &a0)
extern "C" Q_DECL_EXPORT
QQmlTypeLoaderQmldirContent *ritual_ZN27QQmlTypeLoaderQmldirContentaSERKS_(
    QQmlTypeLoaderQmldirContent *self,
    const QQmlTypeLoaderQmldirContent *a0) {
  return &(self->operator=(*a0));
}

//  bool QQmlTypeLoaderQmldirContent::hasContent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQmlTypeLoaderQmldirContent10hasContentEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return self->hasContent();
}

//  bool QQmlTypeLoaderQmldirContent::hasError() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQmlTypeLoaderQmldirContent8hasErrorEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return self->hasError();
}

//  QList<QQmlError> QQmlTypeLoaderQmldirContent::errors(const QString &uri,
//      const QUrl &url) const
extern "C" Q_DECL_EXPORT
QList<QQmlError> *ritual_ZNK27QQmlTypeLoaderQmldirContent6errorsERK7QStringRK4QUrl(
    const QQmlTypeLoaderQmldirContent *self,
    const QString *uri,
    const QUrl *url) {
  return new QList<QQmlError>(self->errors(*uri, *url));
}

//  bool QQmlTypeLoaderQmldirContent::hasTypeNamespace() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQmlTypeLoaderQmldirContent16hasTypeNamespaceEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return self->hasTypeNamespace();
}

//  QString QQmlTypeLoaderQmldirContent::typeNamespace() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QQmlTypeLoaderQmldirContent13typeNamespaceEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QString(self->typeNamespace());
}

//  QQmlDirComponents QQmlTypeLoaderQmldirContent::components() const
extern "C" Q_DECL_EXPORT
QQmlDirComponents *ritual_ZNK27QQmlTypeLoaderQmldirContent10componentsEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QQmlDirComponents(self->components());
}

//  QQmlDirScripts QQmlTypeLoaderQmldirContent::scripts() const
extern "C" Q_DECL_EXPORT
QQmlDirScripts *ritual_ZNK27QQmlTypeLoaderQmldirContent7scriptsEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QQmlDirScripts(self->scripts());
}

//  QQmlDirPlugins QQmlTypeLoaderQmldirContent::plugins() const
extern "C" Q_DECL_EXPORT
QQmlDirPlugins *ritual_ZNK27QQmlTypeLoaderQmldirContent7pluginsEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QQmlDirPlugins(self->plugins());
}

//  QQmlDirImports QQmlTypeLoaderQmldirContent::imports() const
extern "C" Q_DECL_EXPORT
QQmlDirImports *ritual_ZNK27QQmlTypeLoaderQmldirContent7importsEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QQmlDirImports(self->imports());
}

//  QString QQmlTypeLoaderQmldirContent::qmldirLocation() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QQmlTypeLoaderQmldirContent14qmldirLocationEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QString(self->qmldirLocation());
}

//  QString QQmlTypeLoaderQmldirContent::preferredPath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QQmlTypeLoaderQmldirContent13preferredPathEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QString(self->preferredPath());
}

//  QString QQmlTypeLoaderQmldirContent::linkTarget() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QQmlTypeLoaderQmldirContent10linkTargetEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return new QString(self->linkTarget());
}

//  bool QQmlTypeLoaderQmldirContent::hasRedirection() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQmlTypeLoaderQmldirContent14hasRedirectionEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return self->hasRedirection();
}

//  bool QQmlTypeLoaderQmldirContent::designerSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQmlTypeLoaderQmldirContent17designerSupportedEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return self->designerSupported();
}

//  bool QQmlTypeLoaderQmldirContent::hasTypeInfo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQmlTypeLoaderQmldirContent11hasTypeInfoEv(
    const QQmlTypeLoaderQmldirContent *self) {
  return self->hasTypeInfo();
}

//  QQmlTypeLoaderQmldirContent::~QQmlTypeLoaderQmldirContent()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQmlTypeLoaderQmldirContentD1Ev(
    QQmlTypeLoaderQmldirContent *self) {
  delete self;
}

//  a QQmlDirComponents a ritual of QQmlTypeLoaderQmldirContent gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlTypeLoaderQmldirContent__QQmlDirComponents(
    QQmlDirComponents *self) {
  delete self;
}

//  a QQmlDirScripts a ritual of QQmlTypeLoaderQmldirContent gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlTypeLoaderQmldirContent__QQmlDirScripts(
    QQmlDirScripts *self) {
  delete self;
}

//  a QQmlDirPlugins a ritual of QQmlTypeLoaderQmldirContent gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlTypeLoaderQmldirContent__QQmlDirPlugins(
    QQmlDirPlugins *self) {
  delete self;
}

//  a QQmlDirImports a ritual of QQmlTypeLoaderQmldirContent gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlTypeLoaderQmldirContent__QQmlDirImports(
    QQmlDirImports *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmldirparser_p.h>

//  reads the data member QQmlDirParser QQmlTypeLoaderQmldirContent::m_parser
extern "C" Q_DECL_EXPORT
QQmlDirParser *ritual_get_27QQmlTypeLoaderQmldirContent8m_parser(
    QQmlTypeLoaderQmldirContent *self) {
  return &self->m_parser;
}

//  writes the data member QQmlDirParser
//      QQmlTypeLoaderQmldirContent::m_parser
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlTypeLoaderQmldirContent8m_parser(
    QQmlTypeLoaderQmldirContent *self,
    const QQmlDirParser *value) {
  self->m_parser = *value;
}

//  reads the data member QString QQmlTypeLoaderQmldirContent::m_location
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QQmlTypeLoaderQmldirContent10m_location(
    QQmlTypeLoaderQmldirContent *self) {
  return new QString(self->m_location);
}

//  writes the data member QString QQmlTypeLoaderQmldirContent::m_location
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlTypeLoaderQmldirContent10m_location(
    QQmlTypeLoaderQmldirContent *self,
    const QString *value) {
  self->m_location = *value;
}

//  reads the data member bool QQmlTypeLoaderQmldirContent::m_hasContent
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQmlTypeLoaderQmldirContent12m_hasContent(
    QQmlTypeLoaderQmldirContent *self) {
  return self->m_hasContent;
}

//  writes the data member bool QQmlTypeLoaderQmldirContent::m_hasContent
extern "C" Q_DECL_EXPORT
void ritual_set_27QQmlTypeLoaderQmldirContent12m_hasContent(
    QQmlTypeLoaderQmldirContent *self,
    bool value) {
  self->m_hasContent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlTypeLoaderQmldirContent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTypeLoaderQmldirContent() {
  return new QMetaType(QMetaType::fromType<QQmlTypeLoaderQmldirContent>());
}
