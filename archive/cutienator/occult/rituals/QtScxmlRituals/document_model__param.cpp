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

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1162, as _ZN13DocumentModel5Param6acceptEPNS_11NodeVisitorE
inline void DocumentModel::Param::accept(DocumentModel::NodeVisitor *visitor)
{
    visitor->visit(this);
}
//  -----------------------------------------------------------------------

//  A DocumentModel::Param that Python can take functions over in. Every DocumentModel::Param
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteDocumentModel_ParamCall0)(const void *, DocumentModel::NodeVisitor *, int *);
typedef void * (*CuteDocumentModel_ParamCall1)(const void *, int *);
typedef void * (*CuteDocumentModel_ParamCall2)(const void *, int *);
typedef void * (*CuteDocumentModel_ParamCall3)(const void *, int *);
typedef void * (*CuteDocumentModel_ParamCall4)(const void *, int *);
typedef void * (*CuteDocumentModel_ParamCall5)(const void *, int *);
typedef void * (*CuteDocumentModel_ParamCall6)(const void *, int *);
typedef void * (*CuteDocumentModel_ParamCall7)(const void *, int *);
typedef void * (*CuteDocumentModel_ParamCall8)(const void *, int *);
class CuteDocumentModel_Param : public DocumentModel::Param {
public:
  using DocumentModel::Param::Param;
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

  //  void DocumentModel::Param::accept(NodeVisitor *visitor)
  void accept(DocumentModel::NodeVisitor *visitor) override {
    if (taken[0]) {
      int handled = 0;
      CuteDocumentModel_ParamCall0 call = reinterpret_cast<CuteDocumentModel_ParamCall0>(taken[0]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    DocumentModel::Param::accept(visitor);
  }

  //  If *DocumentModel::Node::asIf()
  DocumentModel::If *asIf() override {
    if (taken[1]) {
      int handled = 0;
      CuteDocumentModel_ParamCall1 call = reinterpret_cast<CuteDocumentModel_ParamCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::If *>(given);
    }
    return DocumentModel::Node::asIf();
  }

  //  Send *DocumentModel::Node::asSend()
  DocumentModel::Send *asSend() override {
    if (taken[2]) {
      int handled = 0;
      CuteDocumentModel_ParamCall2 call = reinterpret_cast<CuteDocumentModel_ParamCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Send *>(given);
    }
    return DocumentModel::Node::asSend();
  }

  //  Invoke *DocumentModel::Node::asInvoke()
  DocumentModel::Invoke *asInvoke() override {
    if (taken[3]) {
      int handled = 0;
      CuteDocumentModel_ParamCall3 call = reinterpret_cast<CuteDocumentModel_ParamCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Invoke *>(given);
    }
    return DocumentModel::Node::asInvoke();
  }

  //  Script *DocumentModel::Node::asScript()
  DocumentModel::Script *asScript() override {
    if (taken[4]) {
      int handled = 0;
      CuteDocumentModel_ParamCall4 call = reinterpret_cast<CuteDocumentModel_ParamCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Script *>(given);
    }
    return DocumentModel::Node::asScript();
  }

  //  State *DocumentModel::Node::asState()
  DocumentModel::State *asState() override {
    if (taken[5]) {
      int handled = 0;
      CuteDocumentModel_ParamCall5 call = reinterpret_cast<CuteDocumentModel_ParamCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::State *>(given);
    }
    return DocumentModel::Node::asState();
  }

  //  Transition *DocumentModel::Node::asTransition()
  DocumentModel::Transition *asTransition() override {
    if (taken[6]) {
      int handled = 0;
      CuteDocumentModel_ParamCall6 call = reinterpret_cast<CuteDocumentModel_ParamCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Transition *>(given);
    }
    return DocumentModel::Node::asTransition();
  }

  //  HistoryState *DocumentModel::Node::asHistoryState()
  DocumentModel::HistoryState *asHistoryState() override {
    if (taken[7]) {
      int handled = 0;
      CuteDocumentModel_ParamCall7 call = reinterpret_cast<CuteDocumentModel_ParamCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::HistoryState *>(given);
    }
    return DocumentModel::Node::asHistoryState();
  }

  //  Scxml *DocumentModel::Node::asScxml()
  DocumentModel::Scxml *asScxml() override {
    if (taken[8]) {
      int handled = 0;
      CuteDocumentModel_ParamCall8 call = reinterpret_cast<CuteDocumentModel_ParamCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Scxml *>(given);
    }
    return DocumentModel::Node::asScxml();
  }
};

//  DocumentModel::Param::Param(const XmlLocation &xmlLocation)
extern "C" Q_DECL_EXPORT
DocumentModel::Param *ritual_ZN13DocumentModel5ParamC1ERKNS_11XmlLocationE(
    const DocumentModel::XmlLocation *xmlLocation) {
  return new CuteDocumentModel_Param(*xmlLocation);
}

//  void DocumentModel::Param::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DocumentModel5Param6acceptEPNS_11NodeVisitorE(
    DocumentModel::Param *self,
    DocumentModel::NodeVisitor *visitor) {
  self->accept(visitor);
}

//  a Python function taken by a CuteDocumentModel_Param, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DocumentModel_Param(
    DocumentModel::Param *self,
    const char *key,
    void *call) {
  return static_cast<CuteDocumentModel_Param *>(self)->take(key, call);
}

//  void DocumentModel::Param::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13DocumentModel5Param6acceptEPNS_11NodeVisitorE(
    DocumentModel::Param *self,
    DocumentModel::NodeVisitor *visitor) {
  self->DocumentModel::Param::accept(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DocumentModel::Param::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel5Param4name(DocumentModel::Param *self) {
  return new QString(self->name);
}

//  writes the data member QString DocumentModel::Param::name
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel5Param4name(
    DocumentModel::Param *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString DocumentModel::Param::expr
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel5Param4expr(DocumentModel::Param *self) {
  return new QString(self->expr);
}

//  writes the data member QString DocumentModel::Param::expr
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel5Param4expr(
    DocumentModel::Param *self,
    const QString *value) {
  self->expr = *value;
}

//  reads the data member QString DocumentModel::Param::location
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DocumentModel5Param8location(
    DocumentModel::Param *self) {
  return new QString(self->location);
}

//  writes the data member QString DocumentModel::Param::location
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel5Param8location(
    DocumentModel::Param *self,
    const QString *value) {
  self->location = *value;
}

//  QList<DocumentModel::Param *>::QList()
extern "C" Q_DECL_EXPORT
QList<DocumentModel::Param *> *ritual_list_make_DocumentModel__Param_ptr() {
  return new QList<DocumentModel::Param *>();
}

//  void QList<DocumentModel::Param *>::append(const DocumentModel::Param *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DocumentModel__Param_ptr(
    QList<DocumentModel::Param *> *self,
    DocumentModel::Param *element) {
  self->append(element);
}

//  qsizetype QList<DocumentModel::Param *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DocumentModel__Param_ptr(
    const QList<DocumentModel::Param *> *self) {
  return self->size();
}

//  const DocumentModel::Param * &QList<DocumentModel::Param *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
DocumentModel::Param *ritual_list_at_DocumentModel__Param_ptr(
    const QList<DocumentModel::Param *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DocumentModel::Param *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DocumentModel__Param_ptr(
    QList<DocumentModel::Param *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DocumentModel::Param, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DocumentModel_Param() {
  return new QMetaType(QMetaType::fromType<DocumentModel::Param>());
}

//  the QMetaType of QList<DocumentModel::Param *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DocumentModel__Param_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DocumentModel::Param *>>());
}

//  the QMetaSequence of QList<DocumentModel::Param *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DocumentModel__Param_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DocumentModel::Param *>>());
}
