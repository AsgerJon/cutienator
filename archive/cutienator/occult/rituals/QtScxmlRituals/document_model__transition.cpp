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

//  from ../qtscxml/src/scxml/qscxmlcompiler.cpp, line 1249, as _ZN13DocumentModel10Transition6acceptEPNS_11NodeVisitorE
inline void DocumentModel::Transition::accept(DocumentModel::NodeVisitor *visitor)
{
    if (visitor->visit(this)) {
        visitor->visit(&instructionsOnTransition);
    }
    visitor->endVisit(this);
}
//  -----------------------------------------------------------------------

//  A DocumentModel::Transition that Python can take functions over in. Every DocumentModel::Transition
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteDocumentModel_TransitionCall0)(const void *, int *);
typedef void (*CuteDocumentModel_TransitionCall1)(const void *, DocumentModel::NodeVisitor *, int *);
typedef void * (*CuteDocumentModel_TransitionCall2)(const void *, int *);
typedef void * (*CuteDocumentModel_TransitionCall3)(const void *, int *);
typedef void * (*CuteDocumentModel_TransitionCall4)(const void *, int *);
typedef void * (*CuteDocumentModel_TransitionCall5)(const void *, int *);
typedef void * (*CuteDocumentModel_TransitionCall6)(const void *, int *);
typedef void * (*CuteDocumentModel_TransitionCall7)(const void *, int *);
typedef void * (*CuteDocumentModel_TransitionCall8)(const void *, int *);
class CuteDocumentModel_Transition : public DocumentModel::Transition {
public:
  using DocumentModel::Transition::Transition;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13DocumentModel4Node12asTransitionEv")) {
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
    if (!std::strcmp(key, "_ZN13DocumentModel4Node8asInvokeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node8asScriptEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13DocumentModel4Node7asStateEv")) {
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

  //  Transition *DocumentModel::Transition::asTransition()
  DocumentModel::Transition *asTransition() override {
    if (taken[0]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall0 call = reinterpret_cast<CuteDocumentModel_TransitionCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Transition *>(given);
    }
    return DocumentModel::Transition::asTransition();
  }

  //  void DocumentModel::Transition::accept(NodeVisitor *visitor)
  void accept(DocumentModel::NodeVisitor *visitor) override {
    if (taken[1]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall1 call = reinterpret_cast<CuteDocumentModel_TransitionCall1>(taken[1]);
      call(this, visitor, &handled);
      if (handled) return;
    }
    DocumentModel::Transition::accept(visitor);
  }

  //  If *DocumentModel::Node::asIf()
  DocumentModel::If *asIf() override {
    if (taken[2]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall2 call = reinterpret_cast<CuteDocumentModel_TransitionCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::If *>(given);
    }
    return DocumentModel::Node::asIf();
  }

  //  Send *DocumentModel::Node::asSend()
  DocumentModel::Send *asSend() override {
    if (taken[3]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall3 call = reinterpret_cast<CuteDocumentModel_TransitionCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Send *>(given);
    }
    return DocumentModel::Node::asSend();
  }

  //  Invoke *DocumentModel::Node::asInvoke()
  DocumentModel::Invoke *asInvoke() override {
    if (taken[4]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall4 call = reinterpret_cast<CuteDocumentModel_TransitionCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Invoke *>(given);
    }
    return DocumentModel::Node::asInvoke();
  }

  //  Script *DocumentModel::Node::asScript()
  DocumentModel::Script *asScript() override {
    if (taken[5]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall5 call = reinterpret_cast<CuteDocumentModel_TransitionCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Script *>(given);
    }
    return DocumentModel::Node::asScript();
  }

  //  State *DocumentModel::Node::asState()
  DocumentModel::State *asState() override {
    if (taken[6]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall6 call = reinterpret_cast<CuteDocumentModel_TransitionCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::State *>(given);
    }
    return DocumentModel::Node::asState();
  }

  //  HistoryState *DocumentModel::Node::asHistoryState()
  DocumentModel::HistoryState *asHistoryState() override {
    if (taken[7]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall7 call = reinterpret_cast<CuteDocumentModel_TransitionCall7>(taken[7]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::HistoryState *>(given);
    }
    return DocumentModel::Node::asHistoryState();
  }

  //  Scxml *DocumentModel::Node::asScxml()
  DocumentModel::Scxml *asScxml() override {
    if (taken[8]) {
      int handled = 0;
      CuteDocumentModel_TransitionCall8 call = reinterpret_cast<CuteDocumentModel_TransitionCall8>(taken[8]);
      void * given = call(this, &handled);
      if (handled) return static_cast<DocumentModel::Scxml *>(given);
    }
    return DocumentModel::Node::asScxml();
  }
};

//  DocumentModel::Transition::Transition(const XmlLocation &xmlLocation)
extern "C" Q_DECL_EXPORT
DocumentModel::Transition *ritual_ZN13DocumentModel10TransitionC1ERKNS_11XmlLocationE(
    const DocumentModel::XmlLocation *xmlLocation) {
  return new CuteDocumentModel_Transition(*xmlLocation);
}

//  Transition *DocumentModel::Transition::asTransition()
extern "C" Q_DECL_EXPORT
DocumentModel::Transition *ritual_ZN13DocumentModel10Transition12asTransitionEv(
    DocumentModel::Transition *self) {
  return self->asTransition();
}

//  void DocumentModel::Transition::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DocumentModel10Transition6acceptEPNS_11NodeVisitorE(
    DocumentModel::Transition *self,
    DocumentModel::NodeVisitor *visitor) {
  self->accept(visitor);
}

//  a Python function taken by a CuteDocumentModel_Transition, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DocumentModel_Transition(
    DocumentModel::Transition *self,
    const char *key,
    void *call) {
  return static_cast<CuteDocumentModel_Transition *>(self)->take(key, call);
}

//  Transition *DocumentModel::Transition::asTransition()
extern "C" Q_DECL_EXPORT
DocumentModel::Transition *ritual_own_ZN13DocumentModel10Transition12asTransitionEv(
    DocumentModel::Transition *self) {
  return self->DocumentModel::Transition::asTransition();
}

//  void DocumentModel::Transition::accept(NodeVisitor *visitor)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13DocumentModel10Transition6acceptEPNS_11NodeVisitorE(
    DocumentModel::Transition *self,
    DocumentModel::NodeVisitor *visitor) {
  self->DocumentModel::Transition::accept(visitor);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringList DocumentModel::Transition::events
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13DocumentModel10Transition6events(
    DocumentModel::Transition *self) {
  return &self->events;
}

//  writes the data member QStringList DocumentModel::Transition::events
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel10Transition6events(
    DocumentModel::Transition *self,
    const QList<QString> *value) {
  self->events = *value;
}

//  reads the data member QStringList DocumentModel::Transition::targets
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13DocumentModel10Transition7targets(
    DocumentModel::Transition *self) {
  return &self->targets;
}

//  writes the data member QStringList DocumentModel::Transition::targets
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel10Transition7targets(
    DocumentModel::Transition *self,
    const QList<QString> *value) {
  self->targets = *value;
}

//  reads the data member InstructionSequence
//      DocumentModel::Transition::instructionsOnTransition
extern "C" Q_DECL_EXPORT
QList<DocumentModel::Instruction *> *ritual_get_13DocumentModel10Transition24instructionsOnTransition(
    DocumentModel::Transition *self) {
  return &self->instructionsOnTransition;
}

//  writes the data member InstructionSequence
//      DocumentModel::Transition::instructionsOnTransition
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel10Transition24instructionsOnTransition(
    DocumentModel::Transition *self,
    const QList<DocumentModel::Instruction *> *value) {
  self->instructionsOnTransition = *value;
}

//  reads the data member Type DocumentModel::Transition::type
extern "C" Q_DECL_EXPORT
DocumentModel::Transition::Type ritual_get_13DocumentModel10Transition4type(
    DocumentModel::Transition *self) {
  return self->type;
}

//  writes the data member Type DocumentModel::Transition::type
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel10Transition4type(
    DocumentModel::Transition *self,
    DocumentModel::Transition::Type value) {
  self->type = value;
}

//  reads the data member QList<AbstractState *>
//      DocumentModel::Transition::targetStates
extern "C" Q_DECL_EXPORT
QList<DocumentModel::AbstractState *> *ritual_get_13DocumentModel10Transition12targetStates(
    DocumentModel::Transition *self) {
  return &self->targetStates;
}

//  writes the data member QList<AbstractState *>
//      DocumentModel::Transition::targetStates
extern "C" Q_DECL_EXPORT
void ritual_set_13DocumentModel10Transition12targetStates(
    DocumentModel::Transition *self,
    const QList<DocumentModel::AbstractState *> *value) {
  self->targetStates = *value;
}

//  QList<DocumentModel::Transition *>::QList()
extern "C" Q_DECL_EXPORT
QList<DocumentModel::Transition *> *ritual_list_make_DocumentModel__Transition_ptr() {
  return new QList<DocumentModel::Transition *>();
}

//  void QList<DocumentModel::Transition *>::append(const
//      DocumentModel::Transition * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DocumentModel__Transition_ptr(
    QList<DocumentModel::Transition *> *self,
    DocumentModel::Transition *element) {
  self->append(element);
}

//  qsizetype QList<DocumentModel::Transition *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DocumentModel__Transition_ptr(
    const QList<DocumentModel::Transition *> *self) {
  return self->size();
}

//  const DocumentModel::Transition * &QList<DocumentModel::Transition
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DocumentModel::Transition *ritual_list_at_DocumentModel__Transition_ptr(
    const QList<DocumentModel::Transition *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DocumentModel::Transition *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DocumentModel__Transition_ptr(
    QList<DocumentModel::Transition *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DocumentModel::Transition, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DocumentModel_Transition() {
  return new QMetaType(QMetaType::fromType<DocumentModel::Transition>());
}

//  the QMetaType of QList<DocumentModel::Transition *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DocumentModel__Transition_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DocumentModel::Transition *>>());
}

//  the QMetaSequence of QList<DocumentModel::Transition *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DocumentModel__Transition_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DocumentModel::Transition *>>());
}
