//  Written by dev_tooling.RitualGenerator from the records of
//  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtXml/qtxmlglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtXml/QtXml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtXml/6.12.0/QtXml/private/qdom_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <qplatformdefs.h>
#include <QtXml/qdom.h>
#include <QtCore/private/qxmlutils_p.h>
#if QT_CONFIG(dom)
#include <QtXml/private/qdom_p.h>
#include <QtXml/private/qdomhelpers_p.h>
#include <QtCore/qatomic.h>
#include <QtCore/qbuffer.h>
#include <QtCore/qiodevice.h>
#if QT_CONFIG(regularexpression)
#include <QtCore/qregularexpression.h>
#endif
#include <QtCore/qtextstream.h>
#include <QtCore/qvariant.h>
#include <QtCore/qshareddata.h>
#include <QtCore/qdebug.h>
#include <QtCore/qxmlstream.h>
#include <QtCore/private/qduplicatetracker_p.h>
#include <QtCore/private/qstringiterator_p.h>
#include <QtCore/qvarlengtharray.h>
#include <stdio.h>
#include <limits>
#include <memory>
#endif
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

//  from src/xml/dom/qdom.cpp, line 1480, as local:qdom.cpp:qNormalizeNode
#if QT_CONFIG(dom)
static void qNormalizeNode(QDomNodePrivate* n)
{
    QDomNodePrivate* p = n->first;
    QDomTextPrivate* t = nullptr;

    while (p) {
        if (p->isText()) {
            if (t) {
                QDomNodePrivate* tmp = p->next;
                t->appendData(p->nodeValue());
                n->removeChild(p);
                p = tmp;
            } else {
                t = static_cast<QDomTextPrivate *>(p);
                p = p->next;
            }
        } else {
            p = p->next;
            t = nullptr;
        }
    }
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1108, as _ZN15QDomNodePrivate5clearEv
#if QT_CONFIG(dom)
inline void QDomNodePrivate::clear()
{
    QDomNodePrivate* p = first;
    QDomNodePrivate* n;

    while (p) {
        n = p->next;
        if (!p->ref.deref())
            delete p;
        p = n;
    }
    first = nullptr;
    last = nullptr;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1502, as _ZN15QDomNodePrivate9normalizeEv
#if QT_CONFIG(dom)
inline void QDomNodePrivate::normalize()
{
    // ### This one has moved from QDomElementPrivate to this position. It is
    // not tested.
    qNormalizeNode(this);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2681, as _ZN23QDomNamedNodeMapPrivateC1EP15QDomNodePrivate
#if QT_CONFIG(dom)
inline QDomNamedNodeMapPrivate::QDomNamedNodeMapPrivate(QDomNodePrivate *pimpl)
    : ref(1)
    , parent(pimpl)
    , readonly(false)
    , appendToParent(false)
{
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2689, as _ZN23QDomNamedNodeMapPrivateD1Ev
#if QT_CONFIG(dom)
inline QDomNamedNodeMapPrivate::~QDomNamedNodeMapPrivate()
{
    clearMap();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3149, as _ZN23QDomDocumentTypePrivate9cloneNodeEb
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomDocumentTypePrivate::cloneNode(bool deep)
{
    QDomNodePrivate* p = new QDomDocumentTypePrivate(this, deep);
    // We are not interested in this node
    p->ref.deref();
    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3157, as _ZN23QDomDocumentTypePrivate12insertBeforeEP15QDomNodePrivateS1_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomDocumentTypePrivate::insertBefore(QDomNodePrivate* newChild, QDomNodePrivate* refChild)
{
    // Call the original implementation
    QDomNodePrivate* p = QDomNodePrivate::insertBefore(newChild, refChild);
    // Update the maps
    if (p && p->isEntity())
        entities->map.insert(p->nodeName(), p);
    else if (p && p->isNotation())
        notations->map.insert(p->nodeName(), p);

    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3170, as _ZN23QDomDocumentTypePrivate11insertAfterEP15QDomNodePrivateS1_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomDocumentTypePrivate::insertAfter(QDomNodePrivate* newChild, QDomNodePrivate* refChild)
{
    // Call the original implementation
    QDomNodePrivate* p = QDomNodePrivate::insertAfter(newChild, refChild);
    // Update the maps
    if (p && p->isEntity())
        entities->map.insert(p->nodeName(), p);
    else if (p && p->isNotation())
        notations->map.insert(p->nodeName(), p);

    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3183, as _ZN23QDomDocumentTypePrivate12replaceChildEP15QDomNodePrivateS1_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomDocumentTypePrivate::replaceChild(QDomNodePrivate* newChild, QDomNodePrivate* oldChild)
{
    // Call the original implementation
    QDomNodePrivate* p = QDomNodePrivate::replaceChild(newChild, oldChild);
    // Update the maps
    if (p) {
        if (oldChild && oldChild->isEntity())
            entities->map.remove(oldChild->nodeName());
        else if (oldChild && oldChild->isNotation())
            notations->map.remove(oldChild->nodeName());

        if (p->isEntity())
            entities->map.insert(p->nodeName(), p);
        else if (p->isNotation())
            notations->map.insert(p->nodeName(), p);
    }

    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3203, as _ZN23QDomDocumentTypePrivate11removeChildEP15QDomNodePrivate
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomDocumentTypePrivate::removeChild(QDomNodePrivate* oldChild)
{
    // Call the original implementation
    QDomNodePrivate* p = QDomNodePrivate::removeChild( oldChild);
    // Update the maps
    if (p && p->isEntity())
        entities->map.remove(p->nodeName());
    else if (p && p->isNotation())
        notations->map.remove(p ->nodeName());

    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3216, as _ZN23QDomDocumentTypePrivate11appendChildEP15QDomNodePrivate
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomDocumentTypePrivate::appendChild(QDomNodePrivate* newChild)
{
    return insertAfter(newChild, nullptr);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2712, as _ZN23QDomNamedNodeMapPrivate8clearMapEv
#if QT_CONFIG(dom)
inline void QDomNamedNodeMapPrivate::clearMap()
{
    // Dereference all of our children if we took references
    if (!appendToParent) {
        auto it = map.constBegin();
        for (; it != map.constEnd(); ++it)
            if (!it.value()->ref.deref())
                delete it.value();
    }
    map.clear();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1135, as _ZN15QDomNodePrivate12insertBeforeEPS_S0_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNodePrivate::insertBefore(QDomNodePrivate* newChild, QDomNodePrivate* refChild)
{
    // Error check
    if (!newChild)
        return nullptr;

    // Error check
    if (newChild == refChild)
        return nullptr;

    // Error check
    if (refChild && refChild->parent() != this)
        return nullptr;

    // "mark lists as dirty"
    QDomDocumentPrivate *const doc = ownerDocument();
    if (doc)
        doc->nodeListTime++;

    // Special handling for inserting a fragment. We just insert
    // all elements of the fragment instead of the fragment itself.
    if (newChild->isDocumentFragment()) {
        // Fragment is empty ?
        if (newChild->first == nullptr)
            return newChild;

        // New parent
        QDomNodePrivate* n = newChild->first;
        while (n)  {
            n->setParent(this);
            n = n->next;
        }

        // Insert at the beginning ?
        if (!refChild || refChild->prev == nullptr) {
            if (first)
                first->prev = newChild->last;
            newChild->last->next = first;
            if (!last)
                last = newChild->last;
            first = newChild->first;
        } else {
            // Insert in the middle
            newChild->last->next = refChild;
            newChild->first->prev = refChild->prev;
            refChild->prev->next = newChild->first;
            refChild->prev = newChild->last;
        }

        // No need to increase the reference since QDomDocumentFragment
        // does not decrease the reference.

        // Remove the nodes from the fragment
        newChild->first = nullptr;
        newChild->last = nullptr;
        return newChild;
    }

    // No more errors can occur now, so we take
    // ownership of the node.
    newChild->ref.ref();

    if (newChild->parent())
        newChild->parent()->removeChild(newChild);

    newChild->setParent(this);

    if (!refChild) {
        if (first)
            first->prev = newChild;
        newChild->next = first;
        if (!last)
            last = newChild;
        first = newChild;
        return newChild;
    }

    if (refChild->prev == nullptr) {
        if (first)
            first->prev = newChild;
        newChild->next = first;
        if (!last)
            last = newChild;
        first = newChild;
        return newChild;
    }

    newChild->next = refChild;
    newChild->prev = refChild->prev;
    refChild->prev->next = newChild;
    refChild->prev = newChild;

    return newChild;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1230, as _ZN15QDomNodePrivate11insertAfterEPS_S0_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNodePrivate::insertAfter(QDomNodePrivate* newChild, QDomNodePrivate* refChild)
{
    // Error check
    if (!newChild)
        return nullptr;

    // Error check
    if (newChild == refChild)
        return nullptr;

    // Error check
    if (refChild && refChild->parent() != this)
        return nullptr;

    // "mark lists as dirty"
    QDomDocumentPrivate *const doc = ownerDocument();
    if (doc)
        doc->nodeListTime++;

    // Special handling for inserting a fragment. We just insert
    // all elements of the fragment instead of the fragment itself.
    if (newChild->isDocumentFragment()) {
        // Fragment is empty ?
        if (newChild->first == nullptr)
            return newChild;

        // New parent
        QDomNodePrivate* n = newChild->first;
        while (n) {
            n->setParent(this);
            n = n->next;
        }

        // Insert at the end
        if (!refChild || refChild->next == nullptr) {
            if (last)
                last->next = newChild->first;
            newChild->first->prev = last;
            if (!first)
                first = newChild->first;
            last = newChild->last;
        } else { // Insert in the middle
            newChild->first->prev = refChild;
            newChild->last->next = refChild->next;
            refChild->next->prev = newChild->last;
            refChild->next = newChild->first;
        }

        // No need to increase the reference since QDomDocumentFragment
        // does not decrease the reference.

        // Remove the nodes from the fragment
        newChild->first = nullptr;
        newChild->last = nullptr;
        return newChild;
    }

    // Release new node from its current parent
    if (newChild->parent())
        newChild->parent()->removeChild(newChild);

    // No more errors can occur now, so we take
    // ownership of the node
    newChild->ref.ref();

    newChild->setParent(this);

    // Insert at the end
    if (!refChild) {
        if (last)
            last->next = newChild;
        newChild->prev = last;
        if (!first)
            first = newChild;
        last = newChild;
        return newChild;
    }

    if (refChild->next == nullptr) {
        if (last)
            last->next = newChild;
        newChild->prev = last;
        if (!first)
            first = newChild;
        last = newChild;
        return newChild;
    }

    newChild->prev = refChild;
    newChild->next = refChild->next;
    refChild->next->prev = newChild;
    refChild->next = newChild;

    return newChild;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1326, as _ZN15QDomNodePrivate12replaceChildEPS_S0_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNodePrivate::replaceChild(QDomNodePrivate* newChild, QDomNodePrivate* oldChild)
{
    if (!newChild || !oldChild)
        return nullptr;
    if (oldChild->parent() != this)
        return nullptr;
    if (newChild == oldChild)
        return nullptr;

    // mark lists as dirty
    QDomDocumentPrivate *const doc = ownerDocument();
    if (doc)
        doc->nodeListTime++;

    // Special handling for inserting a fragment. We just insert
    // all elements of the fragment instead of the fragment itself.
    if (newChild->isDocumentFragment()) {
        // Fragment is empty ?
        if (newChild->first == nullptr)
            return newChild;

        // New parent
        QDomNodePrivate* n = newChild->first;
        while (n) {
            n->setParent(this);
            n = n->next;
        }


        if (oldChild->next)
            oldChild->next->prev = newChild->last;
        if (oldChild->prev)
            oldChild->prev->next = newChild->first;

        newChild->last->next = oldChild->next;
        newChild->first->prev = oldChild->prev;

        if (first == oldChild)
            first = newChild->first;
        if (last == oldChild)
            last = newChild->last;

        oldChild->setNoParent();
        oldChild->next = nullptr;
        oldChild->prev = nullptr;

        // No need to increase the reference since QDomDocumentFragment
        // does not decrease the reference.

        // Remove the nodes from the fragment
        newChild->first = nullptr;
        newChild->last = nullptr;

        // We are no longer interested in the old node
        oldChild->ref.deref();

        return oldChild;
    }

    // No more errors can occur now, so we take
    // ownership of the node
    newChild->ref.ref();

    // Release new node from its current parent
    if (newChild->parent())
        newChild->parent()->removeChild(newChild);

    newChild->setParent(this);

    if (oldChild->next)
        oldChild->next->prev = newChild;
    if (oldChild->prev)
        oldChild->prev->next = newChild;

    newChild->next = oldChild->next;
    newChild->prev = oldChild->prev;

    if (first == oldChild)
        first = newChild;
    if (last == oldChild)
        last = newChild;

    oldChild->setNoParent();
    oldChild->next = nullptr;
    oldChild->prev = nullptr;

    // We are no longer interested in the old node
    oldChild->ref.deref();

    return oldChild;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1418, as _ZN15QDomNodePrivate11removeChildEPS_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNodePrivate::removeChild(QDomNodePrivate* oldChild)
{
    // Error check
    if (oldChild->parent() != this)
        return nullptr;

    // "mark lists as dirty"
    QDomDocumentPrivate *const doc = ownerDocument();
    if (doc)
        doc->nodeListTime++;

    // Perhaps oldChild was just created with "createElement" or that. In this case
    // its parent is QDomDocument but it is not part of the documents child list.
    if (oldChild->next == nullptr && oldChild->prev == nullptr && first != oldChild)
        return nullptr;

    if (oldChild->next)
        oldChild->next->prev = oldChild->prev;
    if (oldChild->prev)
        oldChild->prev->next = oldChild->next;

    if (last == oldChild)
        last = oldChild->prev;
    if (first == oldChild)
        first = oldChild->next;

    oldChild->setNoParent();
    oldChild->next = nullptr;
    oldChild->prev = nullptr;

    // We are no longer interested in the old node
    oldChild->ref.deref();

    return oldChild;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1460, as _ZN15QDomNodePrivate13ownerDocumentEv
#if QT_CONFIG(dom)
inline QDomDocumentPrivate* QDomNodePrivate::ownerDocument()
{
    QDomNodePrivate* p = this;
    while (p && !p->isDocument()) {
        if (!p->hasParent)
            return static_cast<QDomDocumentPrivate *>(p->ownerNode);
        p = p->parent();
    }

    return static_cast<QDomDocumentPrivate *>(p);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3124, as _ZN23QDomDocumentTypePrivateD1Ev
#if QT_CONFIG(dom)
inline QDomDocumentTypePrivate::~QDomDocumentTypePrivate()
{
    if (!entities->ref.deref())
        delete entities;
    if (!notations->ref.deref())
        delete notations;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3132, as _ZN23QDomDocumentTypePrivate4initEv
#if QT_CONFIG(dom)
inline void QDomDocumentTypePrivate::init()
{
    entities = new QDomNamedNodeMapPrivate(this);
    QT_TRY {
        notations = new QDomNamedNodeMapPrivate(this);
        publicId.clear();
        systemId.clear();
        internalSubset.clear();

        entities->setAppendToParent(true);
        notations->setAppendToParent(true);
    } QT_CATCH(...) {
        delete entities;
        QT_RETHROW;
    }
}
#endif  // QT_CONFIG(dom)
//  -----------------------------------------------------------------------

//  A QDomDocumentTypePrivate that Python can take functions over in. Every QDomDocumentTypePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(dom)
typedef void * (*CuteQDomDocumentTypePrivateCall0)(const void *, bool, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomDocumentTypePrivateCall1)(const void *, QDomNodePrivate *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomDocumentTypePrivateCall2)(const void *, QDomNodePrivate *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomDocumentTypePrivateCall3)(const void *, QDomNodePrivate *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomDocumentTypePrivateCall4)(const void *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomDocumentTypePrivateCall5)(const void *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef int (*CuteQDomDocumentTypePrivateCall6)(const void *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomDocumentTypePrivateCall7)(const void *, const QString *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomDocumentTypePrivateCall8)(const void *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomDocumentTypePrivateCall9)(const void *, int *);
#endif  // QT_CONFIG(dom)
class CuteQDomDocumentTypePrivate : public QDomDocumentTypePrivate {
public:
  using QDomDocumentTypePrivate::QDomDocumentTypePrivate;
  CuteQDomDocumentTypePrivate(const QDomDocumentTypePrivate & other) : QDomDocumentTypePrivate(other) {}
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate9cloneNodeEb")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate12insertBeforeEPS_S0_")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate11insertAfterEPS_S0_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate12replaceChildEPS_S0_")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate11removeChildEPS_")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate11appendChildEPS_")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZNK15QDomNodePrivate8nodeTypeEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate12setNodeValueERK7QString")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate9normalizeEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate5clearEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
    return false;
  }

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomDocumentTypePrivate::cloneNode(bool deep)
  QDomNodePrivate *cloneNode(bool deep) override {
    if (taken[0]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall0 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall0>(taken[0]);
      void * given = call(this, deep, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomDocumentTypePrivate::cloneNode(deep);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate
  //      *QDomDocumentTypePrivate::insertBefore(QDomNodePrivate *newChild,
  //      QDomNodePrivate *refChild)
  QDomNodePrivate *insertBefore(
      QDomNodePrivate *newChild,
      QDomNodePrivate *refChild) override {
    if (taken[1]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall1 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall1>(taken[1]);
      void * given = call(this, newChild, refChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomDocumentTypePrivate::insertBefore(newChild, refChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomDocumentTypePrivate::insertAfter(QDomNodePrivate
  //      *newChild, QDomNodePrivate *refChild)
  QDomNodePrivate *insertAfter(
      QDomNodePrivate *newChild,
      QDomNodePrivate *refChild) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall2 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall2>(taken[2]);
      void * given = call(this, newChild, refChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomDocumentTypePrivate::insertAfter(newChild, refChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate
  //      *QDomDocumentTypePrivate::replaceChild(QDomNodePrivate *newChild,
  //      QDomNodePrivate *oldChild)
  QDomNodePrivate *replaceChild(
      QDomNodePrivate *newChild,
      QDomNodePrivate *oldChild) override {
    if (taken[3]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall3 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall3>(taken[3]);
      void * given = call(this, newChild, oldChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomDocumentTypePrivate::replaceChild(newChild, oldChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomDocumentTypePrivate::removeChild(QDomNodePrivate
  //      *oldChild)
  QDomNodePrivate *removeChild(QDomNodePrivate *oldChild) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall4 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall4>(taken[4]);
      void * given = call(this, oldChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomDocumentTypePrivate::removeChild(oldChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomDocumentTypePrivate::appendChild(QDomNodePrivate
  //      *newChild)
  QDomNodePrivate *appendChild(QDomNodePrivate *newChild) override {
    if (taken[5]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall5 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall5>(taken[5]);
      void * given = call(this, newChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomDocumentTypePrivate::appendChild(newChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNode::NodeType QDomDocumentTypePrivate::nodeType() const
  QDomNode::NodeType nodeType() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall6 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall6>(taken[6]);
      int given = call(this, &handled);
      if (handled) return static_cast<QDomNode::NodeType>(given);
    }
    return QDomDocumentTypePrivate::nodeType();
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomNodePrivate::setNodeValue(const QString &v)
  void setNodeValue(const QString &v) override {
    if (taken[7]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall7 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall7>(taken[7]);
      call(this, &v, &handled);
      if (handled) return;
    }
    QDomNodePrivate::setNodeValue(v);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomNodePrivate::normalize()
  void normalize() override {
    if (taken[8]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall8 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QDomNodePrivate::normalize();
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomNodePrivate::clear()
  void clear() override {
    if (taken[9]) {
      int handled = 0;
      CuteQDomDocumentTypePrivateCall9 call = reinterpret_cast<CuteQDomDocumentTypePrivateCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
    QDomNodePrivate::clear();
  }
#endif  // QT_CONFIG(dom)
};

//  QDomDocumentTypePrivate::~QDomDocumentTypePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDomDocumentTypePrivateD1Ev(QDomDocumentTypePrivate *self) {
  delete self;
}

#if QT_CONFIG(dom)
//  void QDomDocumentTypePrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDomDocumentTypePrivate4initEv(
    QDomDocumentTypePrivate *self) {
  self->init();
}
#endif  // QT_CONFIG(dom)

//  QDomNodePrivate *QDomDocumentTypePrivate::cloneNode(bool deep)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN23QDomDocumentTypePrivate9cloneNodeEb(
    QDomDocumentTypePrivate *self,
    bool deep) {
  return self->cloneNode(deep);
}

//  QDomNodePrivate *QDomDocumentTypePrivate::insertBefore(QDomNodePrivate
//      *newChild, QDomNodePrivate *refChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN23QDomDocumentTypePrivate12insertBeforeEP15QDomNodePrivateS1_(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild,
    QDomNodePrivate *refChild) {
  return self->insertBefore(newChild, refChild);
}

//  QDomNodePrivate *QDomDocumentTypePrivate::insertAfter(QDomNodePrivate
//      *newChild, QDomNodePrivate *refChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN23QDomDocumentTypePrivate11insertAfterEP15QDomNodePrivateS1_(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild,
    QDomNodePrivate *refChild) {
  return self->insertAfter(newChild, refChild);
}

//  QDomNodePrivate *QDomDocumentTypePrivate::replaceChild(QDomNodePrivate
//      *newChild, QDomNodePrivate *oldChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN23QDomDocumentTypePrivate12replaceChildEP15QDomNodePrivateS1_(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild,
    QDomNodePrivate *oldChild) {
  return self->replaceChild(newChild, oldChild);
}

//  QDomNodePrivate *QDomDocumentTypePrivate::removeChild(QDomNodePrivate
//      *oldChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN23QDomDocumentTypePrivate11removeChildEP15QDomNodePrivate(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *oldChild) {
  return self->removeChild(oldChild);
}

//  QDomNodePrivate *QDomDocumentTypePrivate::appendChild(QDomNodePrivate
//      *newChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN23QDomDocumentTypePrivate11appendChildEP15QDomNodePrivate(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild) {
  return self->appendChild(newChild);
}

//  QDomNode::NodeType QDomDocumentTypePrivate::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_ZNK23QDomDocumentTypePrivate8nodeTypeEv(
    const QDomDocumentTypePrivate *self) {
  return self->nodeType();
}

//  void QDomDocumentTypePrivate::save(QTextStream &s, int a1, int a2) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QDomDocumentTypePrivate4saveER11QTextStreamii(
    const QDomDocumentTypePrivate *self,
    QTextStream *s,
    int a1,
    int a2) {
  self->save(*s, a1, a2);
}

//  a Python function taken by a CuteQDomDocumentTypePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDomDocumentTypePrivate(
    QDomDocumentTypePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDomDocumentTypePrivate *>(self)->take(key, call);
}

#if QT_CONFIG(dom)
//  QDomNodePrivate *QDomDocumentTypePrivate::insertBefore(QDomNodePrivate
//      *newChild, QDomNodePrivate *refChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_own_ZN23QDomDocumentTypePrivate12insertBeforeEP15QDomNodePrivateS1_(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild,
    QDomNodePrivate *refChild) {
  return self->QDomDocumentTypePrivate::insertBefore(newChild, refChild);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomNodePrivate *QDomDocumentTypePrivate::insertAfter(QDomNodePrivate
//      *newChild, QDomNodePrivate *refChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_own_ZN23QDomDocumentTypePrivate11insertAfterEP15QDomNodePrivateS1_(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild,
    QDomNodePrivate *refChild) {
  return self->QDomDocumentTypePrivate::insertAfter(newChild, refChild);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomNodePrivate *QDomDocumentTypePrivate::replaceChild(QDomNodePrivate
//      *newChild, QDomNodePrivate *oldChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_own_ZN23QDomDocumentTypePrivate12replaceChildEP15QDomNodePrivateS1_(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild,
    QDomNodePrivate *oldChild) {
  return self->QDomDocumentTypePrivate::replaceChild(newChild, oldChild);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomNodePrivate *QDomDocumentTypePrivate::removeChild(QDomNodePrivate
//      *oldChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_own_ZN23QDomDocumentTypePrivate11removeChildEP15QDomNodePrivate(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *oldChild) {
  return self->QDomDocumentTypePrivate::removeChild(oldChild);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomNodePrivate *QDomDocumentTypePrivate::appendChild(QDomNodePrivate
//      *newChild)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_own_ZN23QDomDocumentTypePrivate11appendChildEP15QDomNodePrivate(
    QDomDocumentTypePrivate *self,
    QDomNodePrivate *newChild) {
  return self->QDomDocumentTypePrivate::appendChild(newChild);
}
#endif  // QT_CONFIG(dom)

//  QDomNode::NodeType QDomDocumentTypePrivate::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_own_ZNK23QDomDocumentTypePrivate8nodeTypeEv(
    const QDomDocumentTypePrivate *self) {
  return self->QDomDocumentTypePrivate::nodeType();
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  reads the data member QDomNamedNodeMapPrivate *
//      QDomDocumentTypePrivate::entities
extern "C" Q_DECL_EXPORT
QDomNamedNodeMapPrivate *ritual_get_23QDomDocumentTypePrivate8entities(
    QDomDocumentTypePrivate *self) {
  return self->entities;
}

//  writes the data member QDomNamedNodeMapPrivate *
//      QDomDocumentTypePrivate::entities
extern "C" Q_DECL_EXPORT
void ritual_set_23QDomDocumentTypePrivate8entities(
    QDomDocumentTypePrivate *self,
    QDomNamedNodeMapPrivate *value) {
  self->entities = value;
}

//  reads the data member QDomNamedNodeMapPrivate *
//      QDomDocumentTypePrivate::notations
extern "C" Q_DECL_EXPORT
QDomNamedNodeMapPrivate *ritual_get_23QDomDocumentTypePrivate9notations(
    QDomDocumentTypePrivate *self) {
  return self->notations;
}

//  writes the data member QDomNamedNodeMapPrivate *
//      QDomDocumentTypePrivate::notations
extern "C" Q_DECL_EXPORT
void ritual_set_23QDomDocumentTypePrivate9notations(
    QDomDocumentTypePrivate *self,
    QDomNamedNodeMapPrivate *value) {
  self->notations = value;
}

//  reads the data member QString QDomDocumentTypePrivate::publicId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QDomDocumentTypePrivate8publicId(
    QDomDocumentTypePrivate *self) {
  return new QString(self->publicId);
}

//  writes the data member QString QDomDocumentTypePrivate::publicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QDomDocumentTypePrivate8publicId(
    QDomDocumentTypePrivate *self,
    const QString *value) {
  self->publicId = *value;
}

//  reads the data member QString QDomDocumentTypePrivate::systemId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QDomDocumentTypePrivate8systemId(
    QDomDocumentTypePrivate *self) {
  return new QString(self->systemId);
}

//  writes the data member QString QDomDocumentTypePrivate::systemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QDomDocumentTypePrivate8systemId(
    QDomDocumentTypePrivate *self,
    const QString *value) {
  self->systemId = *value;
}

//  reads the data member QString QDomDocumentTypePrivate::internalSubset
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QDomDocumentTypePrivate14internalSubset(
    QDomDocumentTypePrivate *self) {
  return new QString(self->internalSubset);
}

//  writes the data member QString QDomDocumentTypePrivate::internalSubset
extern "C" Q_DECL_EXPORT
void ritual_set_23QDomDocumentTypePrivate14internalSubset(
    QDomDocumentTypePrivate *self,
    const QString *value) {
  self->internalSubset = *value;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
