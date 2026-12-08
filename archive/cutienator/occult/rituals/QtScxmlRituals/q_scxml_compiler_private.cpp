//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtScxml/qscxmlerror.h>
#if QT_CONFIG(xmlstream)
#include <QtCore/qxmlstream.h>
#endif
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcompiler_p.h>
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#include <QtCore/qxmlstream.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qfile.h>
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#ifndef BUILD_QSCXMLC
#include <QtScxml/private/qscxmlinvokableservice_p.h>
#include <QtScxml/private/qscxmldatamodel_p.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
#include <QtScxml/qscxmlstatemachine.h>
#include <QtScxml/private/qscxmltabledata_p.h>
#include <QtCore/private/qmetaobjectbuilder_p.h>
#endif
#include <QtCore/qmap.h>
#include <functional>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 2438, as _ZN21QScxmlCompilerPrivate13DefaultLoader4loadERK7QStringS3_P5QListIS1_E
inline QByteArray QScxmlCompilerPrivate::DefaultLoader::load(const QString &name, const QString &baseDir, QStringList *errors)
{
    QStringList errs;
    QByteArray contents;
#ifdef BUILD_QSCXMLC
    QString cleanName = name;
    if (name.startsWith(QStringLiteral("file:")))
        cleanName = name.mid(5);
    QFileInfo fInfo(cleanName);
#else
    const QUrl url(name);
    if (!url.isLocalFile() && !url.isRelative())
        errs << QStringLiteral("src attribute is not a local file (%1)").arg(name);
    QFileInfo fInfo(url.isLocalFile() ? url.toLocalFile() : name);
#endif // BUILD_QSCXMLC
    if (fInfo.isRelative())
        fInfo = QFileInfo(QDir(baseDir).filePath(fInfo.filePath()));

    if (!fInfo.exists()) {
        errs << QStringLiteral("src attribute resolves to non existing file (%1)").arg(fInfo.filePath());
    } else {
        QFile f(fInfo.filePath());
        if (f.open(QFile::ReadOnly))
            contents = f.readAll();
        else
            errs << QStringLiteral("Failure opening file %1: %2")
                      .arg(fInfo.filePath(), f.errorString());
    }
    if (errors)
        *errors = errs;

    return contents;
}
//  -----------------------------------------------------------------------

//  QScxmlCompilerPrivate *QScxmlCompilerPrivate::get(QScxmlCompiler
//      *compiler)
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate *ritual_ZN21QScxmlCompilerPrivate3getEP14QScxmlCompiler(
    QScxmlCompiler *compiler) {
  return QScxmlCompilerPrivate::get(compiler);
}

//  QScxmlCompilerPrivate::QScxmlCompilerPrivate(QXmlStreamReader *reader)
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate *ritual_ZN21QScxmlCompilerPrivateC1EP16QXmlStreamReader(
    QXmlStreamReader *reader) {
  return new QScxmlCompilerPrivate(reader);
}

//  bool QScxmlCompilerPrivate::verifyDocument()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate14verifyDocumentEv(
    QScxmlCompilerPrivate *self) {
  return self->verifyDocument();
}

//  DocumentModel::ScxmlDocument *QScxmlCompilerPrivate::scxmlDocument()
//      const
extern "C" Q_DECL_EXPORT
DocumentModel::ScxmlDocument *ritual_ZNK21QScxmlCompilerPrivate13scxmlDocumentEv(
    const QScxmlCompilerPrivate *self) {
  return self->scxmlDocument();
}

//  QString QScxmlCompilerPrivate::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QScxmlCompilerPrivate8fileNameEv(
    const QScxmlCompilerPrivate *self) {
  return new QString(self->fileName());
}

//  void QScxmlCompilerPrivate::setFileName(const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate11setFileNameERK7QString(
    QScxmlCompilerPrivate *self,
    const QString *fileName) {
  self->setFileName(*fileName);
}

//  QScxmlCompiler::Loader *QScxmlCompilerPrivate::loader() const
extern "C" Q_DECL_EXPORT
QScxmlCompiler::Loader *ritual_ZNK21QScxmlCompilerPrivate6loaderEv(
    const QScxmlCompilerPrivate *self) {
  return self->loader();
}

//  void QScxmlCompilerPrivate::setLoader(QScxmlCompiler::Loader *loader)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate9setLoaderEPN14QScxmlCompiler6LoaderE(
    QScxmlCompilerPrivate *self,
    QScxmlCompiler::Loader *loader) {
  self->setLoader(loader);
}

//  bool QScxmlCompilerPrivate::readDocument()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate12readDocumentEv(
    QScxmlCompilerPrivate *self) {
  return self->readDocument();
}

//  void QScxmlCompilerPrivate::parseSubDocument(DocumentModel::Invoke
//      *parentInvoke, QXmlStreamReader *reader, const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate16parseSubDocumentEPN13DocumentModel6InvokeEP16QXmlStreamReaderRK7QString(
    QScxmlCompilerPrivate *self,
    DocumentModel::Invoke *parentInvoke,
    QXmlStreamReader *reader,
    const QString *fileName) {
  self->parseSubDocument(parentInvoke, reader, *fileName);
}

//  bool QScxmlCompilerPrivate::parseSubElement(DocumentModel::Invoke
//      *parentInvoke, QXmlStreamReader *reader, const QString &fileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate15parseSubElementEPN13DocumentModel6InvokeEP16QXmlStreamReaderRK7QString(
    QScxmlCompilerPrivate *self,
    DocumentModel::Invoke *parentInvoke,
    QXmlStreamReader *reader,
    const QString *fileName) {
  return self->parseSubElement(parentInvoke, reader, *fileName);
}

//  QByteArray QScxmlCompilerPrivate::load(const QString &name, bool *ok)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN21QScxmlCompilerPrivate4loadERK7QStringPb(
    QScxmlCompilerPrivate *self,
    const QString *name,
    bool *ok) {
  return new QByteArray(self->load(*name, ok));
}

//  QList<QScxmlError> QScxmlCompilerPrivate::errors() const
extern "C" Q_DECL_EXPORT
QList<QScxmlError> *ritual_ZNK21QScxmlCompilerPrivate6errorsEv(
    const QScxmlCompilerPrivate *self) {
  return new QList<QScxmlError>(self->errors());
}

//  void QScxmlCompilerPrivate::addError(const QString &msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate8addErrorERK7QString(
    QScxmlCompilerPrivate *self,
    const QString *msg) {
  self->addError(*msg);
}

//  void QScxmlCompilerPrivate::addError(const QString &fileName, const
//      DocumentModel::XmlLocation &location, const QString &msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate8addErrorERK7QStringRKN13DocumentModel11XmlLocationES2_(
    QScxmlCompilerPrivate *self,
    const QString *fileName,
    const DocumentModel::XmlLocation *location,
    const QString *msg) {
  self->addError(*fileName, *location, *msg);
}

//  QScxmlStateMachine *QScxmlCompilerPrivate::instantiateStateMachine()
//      const
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_ZNK21QScxmlCompilerPrivate23instantiateStateMachineEv(
    const QScxmlCompilerPrivate *self) {
  return self->instantiateStateMachine();
}

//  void QScxmlCompilerPrivate::instantiateDataModel(QScxmlStateMachine
//      *stateMachine) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK21QScxmlCompilerPrivate20instantiateDataModelEP18QScxmlStateMachine(
    const QScxmlCompilerPrivate *self,
    QScxmlStateMachine *stateMachine) {
  self->instantiateDataModel(stateMachine);
}

//  DocumentModel::AbstractState *QScxmlCompilerPrivate::currentParent()
//      const
extern "C" Q_DECL_EXPORT
DocumentModel::AbstractState *ritual_ZNK21QScxmlCompilerPrivate13currentParentEv(
    const QScxmlCompilerPrivate *self) {
  return self->currentParent();
}

//  DocumentModel::XmlLocation QScxmlCompilerPrivate::xmlLocation() const
extern "C" Q_DECL_EXPORT
DocumentModel::XmlLocation *ritual_ZNK21QScxmlCompilerPrivate11xmlLocationEv(
    const QScxmlCompilerPrivate *self) {
  return new DocumentModel::XmlLocation(self->xmlLocation());
}

//  bool QScxmlCompilerPrivate::maybeId(const QXmlStreamAttributes
//      &attributes, QString *id)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate7maybeIdERK20QXmlStreamAttributesP7QString(
    QScxmlCompilerPrivate *self,
    const QXmlStreamAttributes *attributes,
    QString *id) {
  return self->maybeId(*attributes, id);
}

//  DocumentModel::If *QScxmlCompilerPrivate::lastIf()
extern "C" Q_DECL_EXPORT
DocumentModel::If *ritual_ZN21QScxmlCompilerPrivate6lastIfEv(
    QScxmlCompilerPrivate *self) {
  return self->lastIf();
}

//  bool QScxmlCompilerPrivate::checkAttributes(const QXmlStreamAttributes
//      &attributes, const QStringList &requiredNames, const QStringList
//      &optionalNames)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate15checkAttributesERK20QXmlStreamAttributesRK5QListI7QStringES7_(
    QScxmlCompilerPrivate *self,
    const QXmlStreamAttributes *attributes,
    const QList<QString> *requiredNames,
    const QList<QString> *optionalNames) {
  return self->checkAttributes(*attributes, *requiredNames, *optionalNames);
}

//  bool QScxmlCompilerPrivate::preReadElementScxml()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19preReadElementScxmlEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementScxml();
}

//  bool QScxmlCompilerPrivate::preReadElementState()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19preReadElementStateEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementState();
}

//  bool QScxmlCompilerPrivate::preReadElementParallel()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22preReadElementParallelEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementParallel();
}

//  bool QScxmlCompilerPrivate::preReadElementInitial()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21preReadElementInitialEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementInitial();
}

//  bool QScxmlCompilerPrivate::preReadElementTransition()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate24preReadElementTransitionEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementTransition();
}

//  bool QScxmlCompilerPrivate::preReadElementFinal()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19preReadElementFinalEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementFinal();
}

//  bool QScxmlCompilerPrivate::preReadElementHistory()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21preReadElementHistoryEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementHistory();
}

//  bool QScxmlCompilerPrivate::preReadElementOnEntry()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21preReadElementOnEntryEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementOnEntry();
}

//  bool QScxmlCompilerPrivate::preReadElementOnExit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20preReadElementOnExitEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementOnExit();
}

//  bool QScxmlCompilerPrivate::preReadElementRaise()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19preReadElementRaiseEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementRaise();
}

//  bool QScxmlCompilerPrivate::preReadElementIf()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate16preReadElementIfEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementIf();
}

//  bool QScxmlCompilerPrivate::preReadElementElseIf()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20preReadElementElseIfEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementElseIf();
}

//  bool QScxmlCompilerPrivate::preReadElementElse()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate18preReadElementElseEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementElse();
}

//  bool QScxmlCompilerPrivate::preReadElementForeach()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21preReadElementForeachEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementForeach();
}

//  bool QScxmlCompilerPrivate::preReadElementLog()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate17preReadElementLogEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementLog();
}

//  bool QScxmlCompilerPrivate::preReadElementDataModel()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate23preReadElementDataModelEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementDataModel();
}

//  bool QScxmlCompilerPrivate::preReadElementData()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate18preReadElementDataEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementData();
}

//  bool QScxmlCompilerPrivate::preReadElementAssign()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20preReadElementAssignEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementAssign();
}

//  bool QScxmlCompilerPrivate::preReadElementDoneData()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22preReadElementDoneDataEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementDoneData();
}

//  bool QScxmlCompilerPrivate::preReadElementContent()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21preReadElementContentEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementContent();
}

//  bool QScxmlCompilerPrivate::preReadElementParam()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19preReadElementParamEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementParam();
}

//  bool QScxmlCompilerPrivate::preReadElementScript()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20preReadElementScriptEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementScript();
}

//  bool QScxmlCompilerPrivate::preReadElementSend()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate18preReadElementSendEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementSend();
}

//  bool QScxmlCompilerPrivate::preReadElementCancel()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20preReadElementCancelEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementCancel();
}

//  bool QScxmlCompilerPrivate::preReadElementInvoke()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20preReadElementInvokeEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementInvoke();
}

//  bool QScxmlCompilerPrivate::preReadElementFinalize()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22preReadElementFinalizeEv(
    QScxmlCompilerPrivate *self) {
  return self->preReadElementFinalize();
}

//  bool QScxmlCompilerPrivate::postReadElementScxml()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20postReadElementScxmlEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementScxml();
}

//  bool QScxmlCompilerPrivate::postReadElementState()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20postReadElementStateEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementState();
}

//  bool QScxmlCompilerPrivate::postReadElementParallel()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate23postReadElementParallelEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementParallel();
}

//  bool QScxmlCompilerPrivate::postReadElementInitial()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22postReadElementInitialEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementInitial();
}

//  bool QScxmlCompilerPrivate::postReadElementTransition()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate25postReadElementTransitionEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementTransition();
}

//  bool QScxmlCompilerPrivate::postReadElementFinal()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20postReadElementFinalEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementFinal();
}

//  bool QScxmlCompilerPrivate::postReadElementHistory()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22postReadElementHistoryEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementHistory();
}

//  bool QScxmlCompilerPrivate::postReadElementOnEntry()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22postReadElementOnEntryEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementOnEntry();
}

//  bool QScxmlCompilerPrivate::postReadElementOnExit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21postReadElementOnExitEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementOnExit();
}

//  bool QScxmlCompilerPrivate::postReadElementRaise()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20postReadElementRaiseEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementRaise();
}

//  bool QScxmlCompilerPrivate::postReadElementIf()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate17postReadElementIfEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementIf();
}

//  bool QScxmlCompilerPrivate::postReadElementElseIf()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21postReadElementElseIfEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementElseIf();
}

//  bool QScxmlCompilerPrivate::postReadElementElse()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19postReadElementElseEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementElse();
}

//  bool QScxmlCompilerPrivate::postReadElementForeach()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22postReadElementForeachEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementForeach();
}

//  bool QScxmlCompilerPrivate::postReadElementLog()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate18postReadElementLogEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementLog();
}

//  bool QScxmlCompilerPrivate::postReadElementDataModel()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate24postReadElementDataModelEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementDataModel();
}

//  bool QScxmlCompilerPrivate::postReadElementData()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19postReadElementDataEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementData();
}

//  bool QScxmlCompilerPrivate::postReadElementAssign()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21postReadElementAssignEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementAssign();
}

//  bool QScxmlCompilerPrivate::postReadElementDoneData()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate23postReadElementDoneDataEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementDoneData();
}

//  bool QScxmlCompilerPrivate::postReadElementContent()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate22postReadElementContentEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementContent();
}

//  bool QScxmlCompilerPrivate::postReadElementParam()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate20postReadElementParamEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementParam();
}

//  bool QScxmlCompilerPrivate::postReadElementScript()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21postReadElementScriptEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementScript();
}

//  bool QScxmlCompilerPrivate::postReadElementSend()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate19postReadElementSendEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementSend();
}

//  bool QScxmlCompilerPrivate::postReadElementCancel()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21postReadElementCancelEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementCancel();
}

//  bool QScxmlCompilerPrivate::postReadElementInvoke()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate21postReadElementInvokeEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementInvoke();
}

//  bool QScxmlCompilerPrivate::postReadElementFinalize()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate23postReadElementFinalizeEv(
    QScxmlCompilerPrivate *self) {
  return self->postReadElementFinalize();
}

//  bool QScxmlCompilerPrivate::readElement()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate11readElementEv(
    QScxmlCompilerPrivate *self) {
  return self->readElement();
}

//  void QScxmlCompilerPrivate::resetDocument()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate13resetDocumentEv(
    QScxmlCompilerPrivate *self) {
  self->resetDocument();
}

//  void QScxmlCompilerPrivate::currentStateUp()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QScxmlCompilerPrivate14currentStateUpEv(
    QScxmlCompilerPrivate *self) {
  self->currentStateUp();
}

//  bool QScxmlCompilerPrivate::flushInstruction()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate16flushInstructionEv(
    QScxmlCompilerPrivate *self) {
  return self->flushInstruction();
}

//  bool QScxmlCompilerPrivate::checkAttributes(const QXmlStreamAttributes
//      &attributes, QScxmlCompilerPrivate::ParserState::Kind kind)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QScxmlCompilerPrivate15checkAttributesERK20QXmlStreamAttributesNS_11ParserState4KindE(
    QScxmlCompilerPrivate *self,
    const QXmlStreamAttributes *attributes,
    QScxmlCompilerPrivate::ParserState::Kind kind) {
  return self->checkAttributes(*attributes, kind);
}

//  ParserState &QScxmlCompilerPrivate::current()
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::ParserState *ritual_ZN21QScxmlCompilerPrivate7currentEv(
    QScxmlCompilerPrivate *self) {
  return &(self->current());
}

//  ParserState &QScxmlCompilerPrivate::previous()
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::ParserState *ritual_ZN21QScxmlCompilerPrivate8previousEv(
    QScxmlCompilerPrivate *self) {
  return &(self->previous());
}

//  bool QScxmlCompilerPrivate::hasPrevious() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QScxmlCompilerPrivate11hasPreviousEv(
    const QScxmlCompilerPrivate *self) {
  return self->hasPrevious();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QScxmlCompilerPrivate::m_fileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QScxmlCompilerPrivate10m_fileName(
    QScxmlCompilerPrivate *self) {
  return new QString(self->m_fileName);
}

//  writes the data member QString QScxmlCompilerPrivate::m_fileName
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate10m_fileName(
    QScxmlCompilerPrivate *self,
    const QString *value) {
  self->m_fileName = *value;
}

//  reads the data member DocumentModel::StateContainer *
//      QScxmlCompilerPrivate::m_currentState
extern "C" Q_DECL_EXPORT
DocumentModel::StateContainer *ritual_get_21QScxmlCompilerPrivate14m_currentState(
    QScxmlCompilerPrivate *self) {
  return self->m_currentState;
}

//  writes the data member DocumentModel::StateContainer *
//      QScxmlCompilerPrivate::m_currentState
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate14m_currentState(
    QScxmlCompilerPrivate *self,
    DocumentModel::StateContainer *value) {
  self->m_currentState = value;
}

//  reads the data member DefaultLoader
//      QScxmlCompilerPrivate::m_defaultLoader
extern "C" Q_DECL_EXPORT
QScxmlCompilerPrivate::DefaultLoader *ritual_get_21QScxmlCompilerPrivate15m_defaultLoader(
    QScxmlCompilerPrivate *self) {
  return &self->m_defaultLoader;
}

//  writes the data member DefaultLoader
//      QScxmlCompilerPrivate::m_defaultLoader
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate15m_defaultLoader(
    QScxmlCompilerPrivate *self,
    const QScxmlCompilerPrivate::DefaultLoader *value) {
  self->m_defaultLoader = *value;
}

//  reads the data member QScxmlCompiler::Loader *
//      QScxmlCompilerPrivate::m_loader
extern "C" Q_DECL_EXPORT
QScxmlCompiler::Loader *ritual_get_21QScxmlCompilerPrivate8m_loader(
    QScxmlCompilerPrivate *self) {
  return self->m_loader;
}

//  writes the data member QScxmlCompiler::Loader *
//      QScxmlCompilerPrivate::m_loader
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate8m_loader(
    QScxmlCompilerPrivate *self,
    QScxmlCompiler::Loader *value) {
  self->m_loader = value;
}

//  reads the data member QXmlStreamReader * QScxmlCompilerPrivate::m_reader
extern "C" Q_DECL_EXPORT
QXmlStreamReader *ritual_get_21QScxmlCompilerPrivate8m_reader(
    QScxmlCompilerPrivate *self) {
  return self->m_reader;
}

//  writes the data member QXmlStreamReader * QScxmlCompilerPrivate::m_reader
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate8m_reader(
    QScxmlCompilerPrivate *self,
    QXmlStreamReader *value) {
  self->m_reader = value;
}

//  reads the data member QList<QScxmlError> QScxmlCompilerPrivate::m_errors
extern "C" Q_DECL_EXPORT
QList<QScxmlError> *ritual_get_21QScxmlCompilerPrivate8m_errors(
    QScxmlCompilerPrivate *self) {
  return &self->m_errors;
}

//  writes the data member QList<QScxmlError> QScxmlCompilerPrivate::m_errors
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate8m_errors(
    QScxmlCompilerPrivate *self,
    const QList<QScxmlError> *value) {
  self->m_errors = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<QString> QScxmlCompilerPrivate::m_allIds
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_get_21QScxmlCompilerPrivate8m_allIds(
    QScxmlCompilerPrivate *self) {
  return &self->m_allIds;
}

//  writes the data member QSet<QString> QScxmlCompilerPrivate::m_allIds
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate8m_allIds(
    QScxmlCompilerPrivate *self,
    const QSet<QString> *value) {
  self->m_allIds = *value;
}

//  reads the data member QList<ParserState> QScxmlCompilerPrivate::m_stack
extern "C" Q_DECL_EXPORT
QList<QScxmlCompilerPrivate::ParserState> *ritual_get_21QScxmlCompilerPrivate7m_stack(
    QScxmlCompilerPrivate *self) {
  return &self->m_stack;
}

//  writes the data member QList<ParserState> QScxmlCompilerPrivate::m_stack
extern "C" Q_DECL_EXPORT
void ritual_set_21QScxmlCompilerPrivate7m_stack(
    QScxmlCompilerPrivate *self,
    const QList<QScxmlCompilerPrivate::ParserState> *value) {
  self->m_stack = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlCompilerPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlCompilerPrivate() {
  return new QMetaType(QMetaType::fromType<QScxmlCompilerPrivate>());
}
