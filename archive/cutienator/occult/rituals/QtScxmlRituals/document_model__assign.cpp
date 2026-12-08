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

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1208, as _ZN13DocumentModel6Assign6acceptEPNS_11NodeVisitorE
inline void DocumentModel::Assign::accept(DocumentModel::NodeVisitor *visitor)
{
    visitor->visit(this);
}
//  -----------------------------------------------------------------------

//  A DocumentModel::Assign that Python can take functions over in. Every DocumentModel::Assign
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteDocumentModel_AssignCall0)(const void *, DocumentModel::NodeVisitor *, int *);
typedef void * (*CuteDocumentModel_AssignCall1)(const void *, int *);
typedef void * (*CuteDocumentModel_AssignCall2)(const void *, int *);
typedef void * (*CuteDocumentModel_AssignCall3)(const void *, int *);
typedef void * (*CuteDocumentModel_AssignCall4)(const void *, int *);
typedef void * (*CuteDocumentModel_AssignCall5)(const void *, int *);
typedef void * (*CuteDocumentModel_AssignCall6)(const void *, int *);
typedef void * (*CuteDocumentModel_AssignCall7)(const void *, int *);
typedef void * (*CuteDocumentModel_AssignCall8)(const void *, int *);
class CuteDocumentModel_Assign : public DocumentModel::Assign {
public:
  using DocumentModel::Assign::Assign;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13DocumentModel4Node6acceptEPNS_11NodeVisitorE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node4asIfEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node6asSendEv")) {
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

  //  void DocumentModel::Assign::accept(NodeVisitor *visitor)
  void accept(DocumentModel::NodeVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteDocumentModel_AssignCall0 call = reinterpret_cast<CuteDocumentModel_AssignCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    DocumentModel::Assign::accept(visitor);
  }

  //  If *DocumentModel::Node::asIf()
  DocumentModel::If *asIf() override {
    if (taken[1]) {
      int handled = 0;
      CuteDocumentModel_AssignCall1 call = reinterpret_cast<CuteDocumentModel_AssignCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::If *>(given);
    }
    return DocumentModel::Node::asIf();
  }

  //  Send *DocumentModel::Node::asSend()
  DocumentModel::Send *asSend() override {
    if (taken[2]) {
      int handled = 0;
      CuteDocumentModel_AssignCall2 call = reinterpret_cast<CuteDocumentModel_AssignCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Send *>(given);
    }
    return DocumentModel::Node::asSend();
  }

  //  Invoke *DocumentModel::Node::asInvoke()
  DocumentModel::Invoke *asInvoke() override {
    if (taken[3]) {
      int handled = 0;
      CuteDocumentModel_AssignCall3 call = reinterpret_cast<CuteDocumentModel_AssignCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Invoke *>(given);
    }
    return DocumentModel::Node::asInvoke();
  }

  //  Script *DocumentModel::Node::asScript()
  DocumentModel::Script *asScript() override {
    if (taken[4]) {
      int handled = 0;
      CuteDocumentModel_AssignCall4 call = reinterpret_cast<CuteDocumentModel_AssignCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Script *>(given);
    }
    return DocumentModel::Node::asScript();
  }

  //  State *DocumentModel::Node::asState()
  DocumentModel::State *asState() override {
    if (taken[5]) {
      int handled = 0;
      CuteDocumentModel_AssignCall5 call = reinterpret_cast<CuteDocumentModel_AssignCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::State *>(given);
    }
    return DocumentModel::Node::asState();
  }

  //  Transition *DocumentModel::Node::asTransition()
  DocumentModel::Transition *asTransition() override {
    if (taken[6]) {
      int handled = 0;
      CuteDocumentModel_AssignCall6 call = reinterpret_cast<CuteDocumentModel_AssignCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Transition *>(given);
    }
    return DocumentModel::Node::asTransition();
  }

  //  HistoryState *DocumentModel::Node::asHistoryState()
  DocumentModel::HistoryState *asHistoryState() override {
    if (taken[7]) {
      int handled = 0;
      CuteDocumentModel_AssignCall7 call = reinterpret_cast<CuteDocumentModel_AssignCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::HistoryState *>(given);
    }
    return DocumentModel::Node::asHistoryState();
  }

  //  Scxml *DocumentModel::Node::asScxml()
  DocumentModel::Scxml *asScxml() override {
    if (taken[8]) {
      int handled = 0;
      CuteDocumentModel_AssignCall8 call = reinterpret_cast<CuteDocumentModel_AssignCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Scxml *>(given);
    }
    return DocumentModel::Node::asScxml();
  }
};

//  DocumentModel::Assign::Assign(const XmlLocation &xmlLocation)
extern "C" Q_DECL_EXPORT
DocumentModel::Assign *ritual_ZN13DocumentModel6AssignC1ERKNS_11XmlLocationE(
    const DocumentModel::XmlLocation *xmlLocation) {
  return new CuteDocumentModel_Assign(*xmlLocation);
}

//  void DocumentModel::Assign::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DocumentModel6Assign6acceptEPNS_11NodeVisitorE(
    DocumentModel::Assign *self,
    DocumentModel::NodeVisitor *visitor) {
  self->accept(visitor);
}

//  a Python function taken by a CuteDocumentModel_Assign, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DocumentModel_Assign(
    DocumentModel::Assign *self,
    const char *key,
    void *call) {
  return static_cast<CuteDocumentModel_Assign *>(self)->take(key, call);
}

//  void DocumentModel::Assign::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13DocumentModel6Assign6acceptEPNS_11NodeVisitorE(
    DocumentModel::Assign *self,
    DocumentModel::NodeVisitor *visitor) {
  self->DocumentModel::Assign::accept(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DocumentModel::Assign::location
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Assign8location(
    DocumentModel::Assign *self) {
  return new QString(self->location);
}

//  writes the data member QString DocumentModel::Assign::location
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Assign8location(
    DocumentModel::Assign *self,
    const QString *value) {
  self->location = *value;
}

//  reads the data member QString DocumentModel::Assign::expr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Assign4expr(
    DocumentModel::Assign *self) {
  return new QString(self->expr);
}

//  writes the data member QString DocumentModel::Assign::expr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Assign4expr(
    DocumentModel::Assign *self,
    const QString *value) {
  self->expr = *value;
}

//  reads the data member QString DocumentModel::Assign::content
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel6Assign7content(
    DocumentModel::Assign *self) {
  return new QString(self->content);
}

//  writes the data member QString DocumentModel::Assign::content
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel6Assign7content(
    DocumentModel::Assign *self,
    const QString *value) {
  self->content = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DocumentModel::Assign, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DocumentModel_Assign() {
  return new QMetaType(QMetaType::fromType<DocumentModel::Assign>());
}
