//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlcompiler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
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

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1144, as _ZN13DocumentModel4NodeD2Ev
inline DocumentModel::Node::~Node()
{
}

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1184, as _ZN13DocumentModel6Invoke6acceptEPNS_11NodeVisitorE
inline void DocumentModel::Invoke::accept(DocumentModel::NodeVisitor *visitor)
{
    if (visitor->visit(this)) {
        visitor->visit(params);
        visitor->visit(&finalize);
    }
    visitor->endVisit(this);
}
//  -----------------------------------------------------------------------

//  A DocumentModel::Invoke that Python can take functions over in. Every DocumentModel::Invoke
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteDocumentModel_InvokeCall0)(const void *, int *);
typedef void (*CuteDocumentModel_InvokeCall1)(const void *, DocumentModel::NodeVisitor *, int *);
typedef void * (*CuteDocumentModel_InvokeCall2)(const void *, int *);
typedef void * (*CuteDocumentModel_InvokeCall3)(const void *, int *);
typedef void * (*CuteDocumentModel_InvokeCall4)(const void *, int *);
typedef void * (*CuteDocumentModel_InvokeCall5)(const void *, int *);
typedef void * (*CuteDocumentModel_InvokeCall6)(const void *, int *);
typedef void * (*CuteDocumentModel_InvokeCall7)(const void *, int *);
typedef void * (*CuteDocumentModel_InvokeCall8)(const void *, int *);
class CuteDocumentModel_Invoke : public DocumentModel::Invoke {
public:
  using DocumentModel::Invoke::Invoke;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13DocumentModel4Node8asInvokeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node6acceptEPNS_11NodeVisitorE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node4asIfEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node6asSendEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node8asScriptEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node7asStateEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node12asTransitionEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node14asHistoryStateEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node7asScxmlEv")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  Invoke *DocumentModel::Invoke::asInvoke()
  DocumentModel::Invoke *asInvoke() override {
    if (taken[0]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall0 call = reinterpret_cast<CuteDocumentModel_InvokeCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Invoke *>(given);
    }
    return DocumentModel::Invoke::asInvoke();
  }

  //  void DocumentModel::Invoke::accept(NodeVisitor *visitor)
  void accept(DocumentModel::NodeVisitor *visitor) override {
    if (taken[1]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall1 call = reinterpret_cast<CuteDocumentModel_InvokeCall1>(taken[1]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    DocumentModel::Invoke::accept(visitor);
  }

  //  If *DocumentModel::Node::asIf()
  DocumentModel::If *asIf() override {
    if (taken[2]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall2 call = reinterpret_cast<CuteDocumentModel_InvokeCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::If *>(given);
    }
    return DocumentModel::Node::asIf();
  }

  //  Send *DocumentModel::Node::asSend()
  DocumentModel::Send *asSend() override {
    if (taken[3]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall3 call = reinterpret_cast<CuteDocumentModel_InvokeCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Send *>(given);
    }
    return DocumentModel::Node::asSend();
  }

  //  Script *DocumentModel::Node::asScript()
  DocumentModel::Script *asScript() override {
    if (taken[4]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall4 call = reinterpret_cast<CuteDocumentModel_InvokeCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Script *>(given);
    }
    return DocumentModel::Node::asScript();
  }

  //  State *DocumentModel::Node::asState()
  DocumentModel::State *asState() override {
    if (taken[5]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall5 call = reinterpret_cast<CuteDocumentModel_InvokeCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::State *>(given);
    }
    return DocumentModel::Node::asState();
  }

  //  Transition *DocumentModel::Node::asTransition()
  DocumentModel::Transition *asTransition() override {
    if (taken[6]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall6 call = reinterpret_cast<CuteDocumentModel_InvokeCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Transition *>(given);
    }
    return DocumentModel::Node::asTransition();
  }

  //  HistoryState *DocumentModel::Node::asHistoryState()
  DocumentModel::HistoryState *asHistoryState() override {
    if (taken[7]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall7 call = reinterpret_cast<CuteDocumentModel_InvokeCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::HistoryState *>(given);
    }
    return DocumentModel::Node::asHistoryState();
  }

  //  Scxml *DocumentModel::Node::asScxml()
  DocumentModel::Scxml *asScxml() override {
    if (taken[8]) {
      int handled = 0;
      CuteDocumentModel_InvokeCall8 call = reinterpret_cast<CuteDocumentModel_InvokeCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Scxml *>(given);
    }
    return DocumentModel::Node::asScxml();
  }
};

//  DocumentModel::Invoke::Invoke(const XmlLocation &xmlLocation)
extern "C" Q_DECL_EXPORT
DocumentModel::Invoke *ritual_ZN13DocumentModel6InvokeC1ERKNS_11XmlLocationE(
    const DocumentModel::XmlLocation *xmlLocation) {
  return new CuteDocumentModel_Invoke(*xmlLocation);
}

//  Invoke *DocumentModel::Invoke::asInvoke()
extern "C" Q_DECL_EXPORT
DocumentModel::Invoke *ritual_ZN13DocumentModel6Invoke8asInvokeEv(
    DocumentModel::Invoke *self) {
  return self->asInvoke();
}

//  void DocumentModel::Invoke::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DocumentModel6Invoke6acceptEPNS_11NodeVisitorE(
    DocumentModel::Invoke *self,
    DocumentModel::NodeVisitor *visitor) {
  self->accept(visitor);
}

//  a Python function taken by a CuteDocumentModel_Invoke, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DocumentModel_Invoke(
    DocumentModel::Invoke *self,
    const char *key,
    void *call) {
  return static_cast<CuteDocumentModel_Invoke *>(self)->take(key, call);
}

//  Invoke *DocumentModel::Invoke::asInvoke()
extern "C" Q_DECL_EXPORT
DocumentModel::Invoke *ritual_own_ZN13DocumentModel6Invoke8asInvokeEv(
    DocumentModel::Invoke *self) {
  return self->DocumentModel::Invoke::asInvoke();
}

//  void DocumentModel::Invoke::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13DocumentModel6Invoke6acceptEPNS_11NodeVisitorE(
    DocumentModel::Invoke *self,
    DocumentModel::NodeVisitor *visitor) {
  self->DocumentModel::Invoke::accept(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DocumentModel::Invoke::type
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Invoke4type(
    DocumentModel::Invoke *self) {
  return new QString(self->type);
}

//  writes the data member QString DocumentModel::Invoke::type
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke4type(
    DocumentModel::Invoke *self,
    const QString *value) {
  self->type = *value;
}

//  reads the data member QString DocumentModel::Invoke::typeexpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Invoke8typeexpr(
    DocumentModel::Invoke *self) {
  return new QString(self->typeexpr);
}

//  writes the data member QString DocumentModel::Invoke::typeexpr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke8typeexpr(
    DocumentModel::Invoke *self,
    const QString *value) {
  self->typeexpr = *value;
}

//  reads the data member QString DocumentModel::Invoke::src
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Invoke3src(DocumentModel::Invoke *self) {
  return new QString(self->src);
}

//  writes the data member QString DocumentModel::Invoke::src
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke3src(
    DocumentModel::Invoke *self,
    const QString *value) {
  self->src = *value;
}

//  reads the data member QString DocumentModel::Invoke::srcexpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Invoke7srcexpr(
    DocumentModel::Invoke *self) {
  return new QString(self->srcexpr);
}

//  writes the data member QString DocumentModel::Invoke::srcexpr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke7srcexpr(
    DocumentModel::Invoke *self,
    const QString *value) {
  self->srcexpr = *value;
}

//  reads the data member QString DocumentModel::Invoke::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Invoke2id(DocumentModel::Invoke *self) {
  return new QString(self->id);
}

//  writes the data member QString DocumentModel::Invoke::id
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke2id(
    DocumentModel::Invoke *self,
    const QString *value) {
  self->id = *value;
}

//  reads the data member QString DocumentModel::Invoke::idLocation
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Invoke10idLocation(
    DocumentModel::Invoke *self) {
  return new QString(self->idLocation);
}

//  writes the data member QString DocumentModel::Invoke::idLocation
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke10idLocation(
    DocumentModel::Invoke *self,
    const QString *value) {
  self->idLocation = *value;
}

//  reads the data member QStringList DocumentModel::Invoke::namelist
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13DocumentModel6Invoke8namelist(
    DocumentModel::Invoke *self) {
  return &self->namelist;
}

//  writes the data member QStringList DocumentModel::Invoke::namelist
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke8namelist(
    DocumentModel::Invoke *self,
    const QList<QString> *value) {
  self->namelist = *value;
}

//  reads the data member bool DocumentModel::Invoke::autoforward
extern "C" Q_DECL_EXPORT
bool ritual_get_13DocumentModel6Invoke11autoforward(
    DocumentModel::Invoke *self) {
  return self->autoforward;
}

//  writes the data member bool DocumentModel::Invoke::autoforward
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke11autoforward(
    DocumentModel::Invoke *self,
    bool value) {
  self->autoforward = value;
}

//  reads the data member QList<Param *> DocumentModel::Invoke::params
extern "C" Q_DECL_EXPORT
QList<DocumentModel::Param *> *ritual_get_13DocumentModel6Invoke6params(
    DocumentModel::Invoke *self) {
  return &self->params;
}

//  writes the data member QList<Param *> DocumentModel::Invoke::params
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke6params(
    DocumentModel::Invoke *self,
    const QList<DocumentModel::Param *> *value) {
  self->params = *value;
}

//  reads the data member InstructionSequence DocumentModel::Invoke::finalize
extern "C" Q_DECL_EXPORT
QList<DocumentModel::Instruction *> *ritual_get_13DocumentModel6Invoke8finalize(
    DocumentModel::Invoke *self) {
  return &self->finalize;
}

//  writes the data member InstructionSequence
//      DocumentModel::Invoke::finalize
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke8finalize(
    DocumentModel::Invoke *self,
    const QList<DocumentModel::Instruction *> *value) {
  self->finalize = *value;
}

//  QList<DocumentModel::Invoke *>::QList()
extern "C" Q_DECL_EXPORT
QList<DocumentModel::Invoke *> *ritual_list_make_DocumentModel__Invoke_ptr() {
  return new QList<DocumentModel::Invoke *>();
}

//  void QList<DocumentModel::Invoke *>::append(const DocumentModel::Invoke *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DocumentModel__Invoke_ptr(
    QList<DocumentModel::Invoke *> *self,
    DocumentModel::Invoke *element) {
  self->append(element);
}

//  qsizetype QList<DocumentModel::Invoke *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DocumentModel__Invoke_ptr(
    const QList<DocumentModel::Invoke *> *self) {
  return self->size();
}

//  const DocumentModel::Invoke * &QList<DocumentModel::Invoke
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DocumentModel::Invoke *ritual_list_at_DocumentModel__Invoke_ptr(
    const QList<DocumentModel::Invoke *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DocumentModel::Invoke *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DocumentModel__Invoke_ptr(
    QList<DocumentModel::Invoke *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSharedPointer<ScxmlDocument>
//      DocumentModel::Invoke::content
extern "C" Q_DECL_EXPORT
QSharedPointer<DocumentModel::ScxmlDocument> *ritual_get_13DocumentModel6Invoke7content(
    DocumentModel::Invoke *self) {
  return new QSharedPointer<DocumentModel::ScxmlDocument>(self->content);
}

//  writes the data member QSharedPointer<ScxmlDocument>
//      DocumentModel::Invoke::content
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Invoke7content(
    DocumentModel::Invoke *self,
    const QSharedPointer<DocumentModel::ScxmlDocument> *value) {
  self->content = value ? *value : QSharedPointer<DocumentModel::ScxmlDocument>();
}

//  a QSharedPointer<DocumentModel::ScxmlDocument> Python holds (get)
extern "C" Q_DECL_EXPORT
DocumentModel::ScxmlDocument *ritual_get_DocumentModel_Invoke__qsp_DocumentModel_ScxmlDocument(
    QSharedPointer<DocumentModel::ScxmlDocument> *self) {
  return self->get();
}

//  a QSharedPointer<DocumentModel::ScxmlDocument> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<DocumentModel::ScxmlDocument> *ritual_share_DocumentModel_Invoke__qsp_DocumentModel_ScxmlDocument(
    DocumentModel::ScxmlDocument *self) {
  return new QSharedPointer<DocumentModel::ScxmlDocument>(self);
}

//  a QSharedPointer<DocumentModel::ScxmlDocument> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_DocumentModel_Invoke__qsp_DocumentModel_ScxmlDocument(
    QSharedPointer<DocumentModel::ScxmlDocument> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DocumentModel::Invoke, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DocumentModel_Invoke() {
  return new QMetaType(QMetaType::fromType<DocumentModel::Invoke>());
}

//  the QMetaType of QList<DocumentModel::Invoke *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DocumentModel__Invoke_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DocumentModel::Invoke *>>());
}

//  the QMetaSequence of QList<DocumentModel::Invoke *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DocumentModel__Invoke_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DocumentModel::Invoke *>>());
}
