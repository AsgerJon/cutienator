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

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1176, as _ZN13DocumentModel4Send6acceptEPNS_11NodeVisitorE
inline void DocumentModel::Send::accept(DocumentModel::NodeVisitor *visitor)
{
    if (visitor->visit(this)) {
        visitor->visit(params);
    }
    visitor->endVisit(this);
}
//  -----------------------------------------------------------------------

//  A DocumentModel::Send that Python can take functions over in. Every DocumentModel::Send
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteDocumentModel_SendCall0)(const void *, int *);
typedef void (*CuteDocumentModel_SendCall1)(const void *, DocumentModel::NodeVisitor *, int *);
typedef void * (*CuteDocumentModel_SendCall2)(const void *, int *);
typedef void * (*CuteDocumentModel_SendCall3)(const void *, int *);
typedef void * (*CuteDocumentModel_SendCall4)(const void *, int *);
typedef void * (*CuteDocumentModel_SendCall5)(const void *, int *);
typedef void * (*CuteDocumentModel_SendCall6)(const void *, int *);
typedef void * (*CuteDocumentModel_SendCall7)(const void *, int *);
typedef void * (*CuteDocumentModel_SendCall8)(const void *, int *);
class CuteDocumentModel_Send : public DocumentModel::Send {
public:
  using DocumentModel::Send::Send;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13DocumentModel4Node6asSendEv")) {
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
    if (!std::strcmp(key, "_ZN13DocumentModel4Node8asInvokeEv")) {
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

  //  Send *DocumentModel::Send::asSend()
  DocumentModel::Send *asSend() override {
    if (taken[0]) {
      int handled = 0;
      CuteDocumentModel_SendCall0 call = reinterpret_cast<CuteDocumentModel_SendCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Send *>(given);
    }
    return DocumentModel::Send::asSend();
  }

  //  void DocumentModel::Send::accept(NodeVisitor *visitor)
  void accept(DocumentModel::NodeVisitor *visitor) override {
    if (taken[1]) {
      int handled = 0;
      CuteDocumentModel_SendCall1 call = reinterpret_cast<CuteDocumentModel_SendCall1>(taken[1]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    DocumentModel::Send::accept(visitor);
  }

  //  If *DocumentModel::Node::asIf()
  DocumentModel::If *asIf() override {
    if (taken[2]) {
      int handled = 0;
      CuteDocumentModel_SendCall2 call = reinterpret_cast<CuteDocumentModel_SendCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::If *>(given);
    }
    return DocumentModel::Node::asIf();
  }

  //  Invoke *DocumentModel::Node::asInvoke()
  DocumentModel::Invoke *asInvoke() override {
    if (taken[3]) {
      int handled = 0;
      CuteDocumentModel_SendCall3 call = reinterpret_cast<CuteDocumentModel_SendCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Invoke *>(given);
    }
    return DocumentModel::Node::asInvoke();
  }

  //  Script *DocumentModel::Node::asScript()
  DocumentModel::Script *asScript() override {
    if (taken[4]) {
      int handled = 0;
      CuteDocumentModel_SendCall4 call = reinterpret_cast<CuteDocumentModel_SendCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Script *>(given);
    }
    return DocumentModel::Node::asScript();
  }

  //  State *DocumentModel::Node::asState()
  DocumentModel::State *asState() override {
    if (taken[5]) {
      int handled = 0;
      CuteDocumentModel_SendCall5 call = reinterpret_cast<CuteDocumentModel_SendCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::State *>(given);
    }
    return DocumentModel::Node::asState();
  }

  //  Transition *DocumentModel::Node::asTransition()
  DocumentModel::Transition *asTransition() override {
    if (taken[6]) {
      int handled = 0;
      CuteDocumentModel_SendCall6 call = reinterpret_cast<CuteDocumentModel_SendCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Transition *>(given);
    }
    return DocumentModel::Node::asTransition();
  }

  //  HistoryState *DocumentModel::Node::asHistoryState()
  DocumentModel::HistoryState *asHistoryState() override {
    if (taken[7]) {
      int handled = 0;
      CuteDocumentModel_SendCall7 call = reinterpret_cast<CuteDocumentModel_SendCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::HistoryState *>(given);
    }
    return DocumentModel::Node::asHistoryState();
  }

  //  Scxml *DocumentModel::Node::asScxml()
  DocumentModel::Scxml *asScxml() override {
    if (taken[8]) {
      int handled = 0;
      CuteDocumentModel_SendCall8 call = reinterpret_cast<CuteDocumentModel_SendCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Scxml *>(given);
    }
    return DocumentModel::Node::asScxml();
  }
};

//  DocumentModel::Send::Send(const XmlLocation &xmlLocation)
extern "C" Q_DECL_EXPORT
DocumentModel::Send *ritual_ZN13DocumentModel4SendC1ERKNS_11XmlLocationE(
    const DocumentModel::XmlLocation *xmlLocation) {
  return new CuteDocumentModel_Send(*xmlLocation);
}

//  Send *DocumentModel::Send::asSend()
extern "C" Q_DECL_EXPORT
DocumentModel::Send *ritual_ZN13DocumentModel4Send6asSendEv(
    DocumentModel::Send *self) {
  return self->asSend();
}

//  void DocumentModel::Send::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DocumentModel4Send6acceptEPNS_11NodeVisitorE(
    DocumentModel::Send *self,
    DocumentModel::NodeVisitor *visitor) {
  self->accept(visitor);
}

//  a Python function taken by a CuteDocumentModel_Send, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DocumentModel_Send(
    DocumentModel::Send *self,
    const char *key,
    void *call) {
  return static_cast<CuteDocumentModel_Send *>(self)->take(key, call);
}

//  Send *DocumentModel::Send::asSend()
extern "C" Q_DECL_EXPORT
DocumentModel::Send *ritual_own_ZN13DocumentModel4Send6asSendEv(
    DocumentModel::Send *self) {
  return self->DocumentModel::Send::asSend();
}

//  void DocumentModel::Send::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13DocumentModel4Send6acceptEPNS_11NodeVisitorE(
    DocumentModel::Send *self,
    DocumentModel::NodeVisitor *visitor) {
  self->DocumentModel::Send::accept(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DocumentModel::Send::event
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send5event(DocumentModel::Send *self) {
  return new QString(self->event);
}

//  writes the data member QString DocumentModel::Send::event
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send5event(
    DocumentModel::Send *self,
    const QString *value) {
  self->event = *value;
}

//  reads the data member QString DocumentModel::Send::eventexpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send9eventexpr(
    DocumentModel::Send *self) {
  return new QString(self->eventexpr);
}

//  writes the data member QString DocumentModel::Send::eventexpr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send9eventexpr(
    DocumentModel::Send *self,
    const QString *value) {
  self->eventexpr = *value;
}

//  reads the data member QString DocumentModel::Send::type
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send4type(DocumentModel::Send *self) {
  return new QString(self->type);
}

//  writes the data member QString DocumentModel::Send::type
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send4type(
    DocumentModel::Send *self,
    const QString *value) {
  self->type = *value;
}

//  reads the data member QString DocumentModel::Send::typeexpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send8typeexpr(
    DocumentModel::Send *self) {
  return new QString(self->typeexpr);
}

//  writes the data member QString DocumentModel::Send::typeexpr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send8typeexpr(
    DocumentModel::Send *self,
    const QString *value) {
  self->typeexpr = *value;
}

//  reads the data member QString DocumentModel::Send::target
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send6target(DocumentModel::Send *self) {
  return new QString(self->target);
}

//  writes the data member QString DocumentModel::Send::target
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send6target(
    DocumentModel::Send *self,
    const QString *value) {
  self->target = *value;
}

//  reads the data member QString DocumentModel::Send::targetexpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send10targetexpr(
    DocumentModel::Send *self) {
  return new QString(self->targetexpr);
}

//  writes the data member QString DocumentModel::Send::targetexpr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send10targetexpr(
    DocumentModel::Send *self,
    const QString *value) {
  self->targetexpr = *value;
}

//  reads the data member QString DocumentModel::Send::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send2id(DocumentModel::Send *self) {
  return new QString(self->id);
}

//  writes the data member QString DocumentModel::Send::id
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send2id(
    DocumentModel::Send *self,
    const QString *value) {
  self->id = *value;
}

//  reads the data member QString DocumentModel::Send::idLocation
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send10idLocation(
    DocumentModel::Send *self) {
  return new QString(self->idLocation);
}

//  writes the data member QString DocumentModel::Send::idLocation
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send10idLocation(
    DocumentModel::Send *self,
    const QString *value) {
  self->idLocation = *value;
}

//  reads the data member QString DocumentModel::Send::delay
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send5delay(DocumentModel::Send *self) {
  return new QString(self->delay);
}

//  writes the data member QString DocumentModel::Send::delay
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send5delay(
    DocumentModel::Send *self,
    const QString *value) {
  self->delay = *value;
}

//  reads the data member QString DocumentModel::Send::delayexpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send9delayexpr(
    DocumentModel::Send *self) {
  return new QString(self->delayexpr);
}

//  writes the data member QString DocumentModel::Send::delayexpr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send9delayexpr(
    DocumentModel::Send *self,
    const QString *value) {
  self->delayexpr = *value;
}

//  reads the data member QStringList DocumentModel::Send::namelist
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13DocumentModel4Send8namelist(
    DocumentModel::Send *self) {
  return &self->namelist;
}

//  writes the data member QStringList DocumentModel::Send::namelist
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send8namelist(
    DocumentModel::Send *self,
    const QList<QString> *value) {
  self->namelist = *value;
}

//  reads the data member QList<Param *> DocumentModel::Send::params
extern "C" Q_DECL_EXPORT
QList<DocumentModel::Param *> *ritual_get_13DocumentModel4Send6params(
    DocumentModel::Send *self) {
  return &self->params;
}

//  writes the data member QList<Param *> DocumentModel::Send::params
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send6params(
    DocumentModel::Send *self,
    const QList<DocumentModel::Param *> *value) {
  self->params = *value;
}

//  reads the data member QString DocumentModel::Send::content
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send7content(DocumentModel::Send *self) {
  return new QString(self->content);
}

//  writes the data member QString DocumentModel::Send::content
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send7content(
    DocumentModel::Send *self,
    const QString *value) {
  self->content = *value;
}

//  reads the data member QString DocumentModel::Send::contentexpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel4Send11contentexpr(
    DocumentModel::Send *self) {
  return new QString(self->contentexpr);
}

//  writes the data member QString DocumentModel::Send::contentexpr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel4Send11contentexpr(
    DocumentModel::Send *self,
    const QString *value) {
  self->contentexpr = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DocumentModel::Send, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DocumentModel_Send() {
  return new QMetaType(QMetaType::fromType<DocumentModel::Send>());
}
