//  Written by dev_tooling.RitualGenerator from the records of
//  QtXml/6.12.0/QtXml/private/qdom_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtXml/qtxmlglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtCore/private/qglobal_p.h>
#include <QtXml/QtXml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtXml/private/qdom_p.h>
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

//  from src/xml/dom/qdom.cpp, line 74, as local:qdom.cpp:qt_split_namespace
#if QT_CONFIG(dom)
static void qt_split_namespace(QString& prefix, QString& name, const QString& qName, bool hasURI)
{
    qsizetype i = qName.indexOf(u':');
    if (i == -1) {
        if (hasURI)
            prefix = u""_s;
        else
            prefix.clear();
        name = qName;
    } else {
        prefix = qName.left(i);
        name = qName.mid(i + 1);
    }
}
#endif  // QT_CONFIG(dom)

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

//  from src/xml/dom/qdom.cpp, line 1454, as _ZN15QDomNodePrivate11appendChildEPS_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNodePrivate::appendChild(QDomNodePrivate* newChild)
{
    // No reference manipulation needed. Done in insertAfter.
    return insertAfter(newChild, nullptr);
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

//  from src/xml/dom/qdom.cpp, line 2724, as _ZNK23QDomNamedNodeMapPrivate9namedItemERK7QString
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNamedNodeMapPrivate::namedItem(const QString& name) const
{
    auto it = map.find(name);
    return it == map.end() ? nullptr : it.value();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2730, as _ZNK23QDomNamedNodeMapPrivate11namedItemNSERK7QStringS2_
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNamedNodeMapPrivate::namedItemNS(const QString& nsURI, const QString& localName) const
{
    auto it = map.constBegin();
    QDomNodePrivate *n;
    for (; it != map.constEnd(); ++it) {
        n = it.value();
        if (!n->prefix.isNull()) {
            // node has a namespace
            if (n->namespaceURI == nsURI && n->name == localName)
                return n;
        }
    }
    return nullptr;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3726, as _ZN15QDomAttrPrivateC1EP19QDomDocumentPrivateP15QDomNodePrivateRK7QString
#if QT_CONFIG(dom)
inline QDomAttrPrivate::QDomAttrPrivate(QDomDocumentPrivate* d, QDomNodePrivate* parent, const QString& name_)
    : QDomNodePrivate(d, parent)
{
    name = name_;
    m_specified = false;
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

//  from src/xml/dom/qdom.cpp, line 2745, as _ZN23QDomNamedNodeMapPrivate12setNamedItemEP15QDomNodePrivate
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNamedNodeMapPrivate::setNamedItem(QDomNodePrivate* arg)
{
    if (readonly || !arg)
        return nullptr;

    if (appendToParent)
        return parent->appendChild(arg);

    QDomNodePrivate *n = map.value(arg->nodeName());
    // We take a reference
    arg->ref.ref();
    map.insert(arg->nodeName(), arg);
    return n;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2781, as _ZN23QDomNamedNodeMapPrivate15removeNamedItemERK7QString
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNamedNodeMapPrivate::removeNamedItem(const QString& name)
{
    if (readonly)
        return nullptr;

    QDomNodePrivate* p = namedItem(name);
    if (p == nullptr)
        return nullptr;
    if (appendToParent)
        return parent->removeChild(p);

    map.remove(p->nodeName());
    // We took a reference, so we have to free one here
    p->ref.deref();
    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2810, as _ZNK23QDomNamedNodeMapPrivate8containsERK7QString
#if QT_CONFIG(dom)
inline bool QDomNamedNodeMapPrivate::contains(const QString& name) const
{
    return map.contains(name);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2815, as _ZNK23QDomNamedNodeMapPrivate10containsNSERK7QStringS2_
#if QT_CONFIG(dom)
inline bool QDomNamedNodeMapPrivate::containsNS(const QString& nsURI, const QString & localName) const
{
    return namedItemNS(nsURI, localName) != nullptr;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2805, as _ZNK23QDomNamedNodeMapPrivate6lengthEv
#if QT_CONFIG(dom)
inline int QDomNamedNodeMapPrivate::length() const
{
    return map.size();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4051, as _ZN18QDomElementPrivate9cloneNodeEb
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomElementPrivate::cloneNode(bool deep)
{
    QDomNodePrivate* p = new QDomElementPrivate(this, deep);
    // We are not interested in this node
    p->ref.deref();
    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4037, as _ZN18QDomElementPrivateC1EPS_b
#if QT_CONFIG(dom)
inline QDomElementPrivate::QDomElementPrivate(QDomElementPrivate* n, bool deep) :
    QDomNodePrivate(n, deep)
{
    m_attr = n->m_attr->clone(this);
    // Reference is down to 0, so we set it to 1 here.
    m_attr->ref.ref();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4045, as _ZN18QDomElementPrivateD1Ev
#if QT_CONFIG(dom)
inline QDomElementPrivate::~QDomElementPrivate()
{
    if (!m_attr->ref.deref())
        delete m_attr;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4059, as _ZNK18QDomElementPrivate9attributeERK7QStringS2_
#if QT_CONFIG(dom)
inline QString QDomElementPrivate::attribute(const QString& name_, const QString& defValue) const
{
    QDomNodePrivate* n = m_attr->namedItem(name_);
    if (!n)
        return defValue;

    return n->nodeValue();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4068, as _ZNK18QDomElementPrivate11attributeNSERK7QStringS2_S2_
#if QT_CONFIG(dom)
inline QString QDomElementPrivate::attributeNS(const QString& nsURI, const QString& localName, const QString& defValue) const
{
    QDomNodePrivate* n = m_attr->namedItemNS(nsURI, localName);
    if (!n)
        return defValue;

    return n->nodeValue();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4112, as _ZN18QDomElementPrivate15removeAttributeERK7QString
#if QT_CONFIG(dom)
inline void QDomElementPrivate::removeAttribute(const QString& aname)
{
    QDomNodePrivate* p = m_attr->removeNamedItem(aname);
    if (p && p->ref.loadRelaxed() == 0)
        delete p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4119, as _ZN18QDomElementPrivate13attributeNodeERK7QString
#if QT_CONFIG(dom)
inline QDomAttrPrivate* QDomElementPrivate::attributeNode(const QString& aname)
{
    return static_cast<QDomAttrPrivate *>(m_attr->namedItem(aname));
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4124, as _ZN18QDomElementPrivate15attributeNodeNSERK7QStringS2_
#if QT_CONFIG(dom)
inline QDomAttrPrivate* QDomElementPrivate::attributeNodeNS(const QString& nsURI, const QString& localName)
{
    return static_cast<QDomAttrPrivate *>(m_attr->namedItemNS(nsURI, localName));
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4129, as _ZN18QDomElementPrivate16setAttributeNodeEP15QDomAttrPrivate
#if QT_CONFIG(dom)
inline QDomAttrPrivate* QDomElementPrivate::setAttributeNode(QDomAttrPrivate* newAttr)
{
    if (!newAttr)
        return nullptr;

    QDomNodePrivate* foundAttr = m_attr->namedItem(newAttr->nodeName());
    if (foundAttr)
        m_attr->removeNamedItem(newAttr->nodeName());

    // Referencing is done by the maps
    m_attr->setNamedItem(newAttr);
    newAttr->setParent(this);

    return static_cast<QDomAttrPrivate *>(foundAttr);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4145, as _ZN18QDomElementPrivate18setAttributeNodeNSEP15QDomAttrPrivate
#if QT_CONFIG(dom)
inline QDomAttrPrivate* QDomElementPrivate::setAttributeNodeNS(QDomAttrPrivate* newAttr)
{
    QDomNodePrivate* n = nullptr;
    if (!newAttr->prefix.isNull())
        n = m_attr->namedItemNS(newAttr->namespaceURI, newAttr->name);

    // Referencing is done by the maps
    m_attr->setNamedItem(newAttr);

    return static_cast<QDomAttrPrivate *>(n);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4157, as _ZN18QDomElementPrivate19removeAttributeNodeEP15QDomAttrPrivate
#if QT_CONFIG(dom)
inline QDomAttrPrivate* QDomElementPrivate::removeAttributeNode(QDomAttrPrivate* oldAttr)
{
    return static_cast<QDomAttrPrivate *>(m_attr->removeNamedItem(oldAttr->nodeName()));
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4162, as _ZNK18QDomElementPrivate12hasAttributeERK7QString
#if QT_CONFIG(dom)
inline bool QDomElementPrivate::hasAttribute(const QString& aname) const
{
    return m_attr->contains(aname);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4167, as _ZNK18QDomElementPrivate14hasAttributeNSERK7QStringS2_
#if QT_CONFIG(dom)
inline bool QDomElementPrivate::hasAttributeNS(const QString& nsURI, const QString& localName) const
{
    return m_attr->containsNS(nsURI, localName);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4172, as _ZNK18QDomElementPrivate4textEv
#if QT_CONFIG(dom)
inline QString QDomElementPrivate::text() const
{
    QString t(u""_s);

    // pre-order depth-first-search; visitation is t += nodeValue()
    if (QDomNodePrivate* p = first) {
        while (true) {
            if (p->isText() || p->isCDATASection()) {
                t += p->nodeValue();
            } else if (p->isElement() && p->first) {
                p = p->first;    // descend into Elements
                continue;
            }

            while (!p->next) {
                p = p->parent(); // ascend into visited parent (pre-order DFS)
                if (p == this)
                    return t; // done
            }

            p = p->next;
        }
    }
    return t;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3785, as local:qdom.cpp:encodeText
#if QT_CONFIG(dom)
static QString encodeText(const QString &str,
                          const bool encodeQuotes = true,
                          const bool performAVN = false,
                          const bool encodeEOLs = false)
{
    QString retval;
    qsizetype start = 0;
    auto appendToOutput = [&](qsizetype cur, const auto &replacement)
    {
        if (start < cur) {
            retval.reserve(str.size() + replacement.size());
            retval.append(QStringView(str).first(cur).sliced(start));
        }
        // Skip over str[cur], replaced by replacement
        start = cur + 1;
        retval.append(replacement);
    };

    const qsizetype len = str.size();
    for (qsizetype cur = 0; cur < len; ++cur) {
        switch (str[cur].unicode()) {
            case u'<':
                appendToOutput(cur, "&lt;"_L1);
                break;
            case u'"':
                if (encodeQuotes)
                    appendToOutput(cur, "&quot;"_L1);
                break;
            case u'&':
                appendToOutput(cur, "&amp;"_L1);
                break;
            case u'>':
                if (cur >= 2 && str[cur - 1] == u']' && str[cur - 2] == u']')
                    appendToOutput(cur, "&gt;"_L1);
                break;
            case u'\r':
                if (performAVN || encodeEOLs)
                    appendToOutput(cur, "&#xd;"_L1);    // \r == 0x0d
                break;
            case u'\n':
                if (performAVN)
                    appendToOutput(cur, "&#xa;"_L1);    // \n == 0x0a
                break;
            case u'\t':
                if (performAVN)
                    appendToOutput(cur, "&#x9;"_L1);    // \t == 0x09
                break;
            default:
                break;
        }
    }
    if (start > 0) {
        retval.append(QStringView(str).first(len).sliced(start));
        return retval;
    }
    return str;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1050, as _ZN15QDomNodePrivateC2EP19QDomDocumentPrivatePS_
#if QT_CONFIG(dom)
inline QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate *doc, QDomNodePrivate *par) : ref(1)
{
    if (par)
        setParent(par);
    else
        setOwnerDocument(doc);
    prev = nullptr;
    next = nullptr;
    first = nullptr;
    last = nullptr;
    createdWithDom1Interface = true;
    lineNumber = -1;
    columnNumber = -1;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1088, as _ZN15QDomNodePrivateD2Ev
#if QT_CONFIG(dom)
inline QDomNodePrivate::~QDomNodePrivate()
{
    QDomNodePrivate *p = this;

    // post-order depth-first-search; visitation is deletion (avoids recursion)
    while (true) {
        if (QDomNodePrivate *c = p->first) {
            p->first = c->next;          // peel firstChild off p
            if (c->ref.deref())
                c->setNoParent();        // survivor: detach, don't descend
            else
                p = c;                   // descend; c's parent() remembers p
        } else {                         // p ran out of children (= is a leaf now)
            if (p == this)
                break;                   // we're done, don't `delete this`
            delete std::exchange(p, p->parent());  // deletes and ascends
        }
    }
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

//  from src/xml/dom/qdom.cpp, line 4198, as _ZNK18QDomElementPrivate4saveER11QTextStreamii
#if QT_CONFIG(dom)
inline void QDomElementPrivate::save(QTextStream& s, int depth, int indent) const
{
    if (!(prev && prev->isText()))
        s << QString(indent < 1 ? 0 : depth * indent, u' ');

    QString qName(name);
    QString nsDecl(u""_s);
    if (!namespaceURI.isNull()) {
        /** ###
         *
         * If we still have QDom, optimize this so that we only declare namespaces that are not
         * yet declared. We loose default namespace mappings, so maybe we should rather store
         * the information that we get from startPrefixMapping()/endPrefixMapping() and use them.
         * Modifications becomes more complex then, however.
         *
         * We cannot do this in a patch release because it would require too invasive changes, and
         * hence possibly behavioral changes.
         */
        if (prefix.isEmpty()) {
            nsDecl = u" xmlns"_s;
        } else {
            qName = prefix + u':' + name;
            nsDecl = u" xmlns:"_s + prefix;
        }
        nsDecl += u"=\""_s + encodeText(namespaceURI) + u'\"';
    }
    s << '<' << qName << nsDecl;


    /* Write out attributes. */
    if (!m_attr->map.isEmpty()) {
        /*
         * To ensure that we always output attributes in a consistent
         * order, sort the attributes before writing them into the
         * stream. (Note that the order may be different than the one
         * that e.g. we've read from a file, or the program order in
         * which these attributes have been populated. We just want to
         * guarantee reproducibile outputs.)
         */
        struct SavedAttribute {
            QString prefix;
            QString name;
            QString encodedValue;
        };

        /* Gather all the attributes to save. */
        QVarLengthArray<SavedAttribute, 8> attributesToSave;
        attributesToSave.reserve(m_attr->map.size());

        QDuplicateTracker<QString> outputtedPrefixes;
        for (const auto &[key, value] : std::as_const(m_attr->map).asKeyValueRange()) {
            Q_UNUSED(key); /* We extract the attribute name from the value. */
            bool mayNeedXmlNS = false;

            SavedAttribute attr;
            attr.name = value->name;
            attr.encodedValue = encodeText(value->value, true, true);
            if (!value->namespaceURI.isNull()) {
                attr.prefix = value->prefix;
                mayNeedXmlNS = true;
            }

            attributesToSave.push_back(std::move(attr));

            /*
             * This is a fix for 138243, as good as it gets.
             *
             * QDomElementPrivate::save() output a namespace
             * declaration if the element is in a namespace, no matter
             * what. This function do as well, meaning that we get two
             * identical namespace declaration if we don't have the if-
             * statement below.
             *
             * This doesn't work when the parent element has the same
             * prefix as us but a different namespace. However, this
             * can only occur by the user modifying the element, and we
             * don't do fixups by that anyway, and hence it's the user
             * responsibility to avoid those situations.
             */

            if (mayNeedXmlNS
                && ((!value->ownerNode || value->ownerNode->prefix != value->prefix)
                    && !outputtedPrefixes.hasSeen(value->prefix)))
            {
                SavedAttribute nsAttr;
                nsAttr.prefix = QStringLiteral("xmlns");
                nsAttr.name = value->prefix;
                nsAttr.encodedValue = encodeText(value->namespaceURI, true, true);
                attributesToSave.push_back(std::move(nsAttr));
            }
        }

        /* Sort the attributes by prefix and name. */
        const auto savedAttributeComparator = [](const SavedAttribute &lhs, const SavedAttribute &rhs)
        {
            const int cmp = QString::compare(lhs.prefix, rhs.prefix);
            return (cmp < 0) || ((cmp == 0) && (lhs.name < rhs.name));
        };

        std::sort(attributesToSave.begin(), attributesToSave.end(), savedAttributeComparator);

        /* Actually stream the sorted attributes. */
        for (const auto &attr : attributesToSave) {
            s << ' ';
            if (!attr.prefix.isEmpty())
                s << attr.prefix << ':';
            s << attr.name << "=\"" << attr.encodedValue << '\"';
        }
    }

    if (last) {
        // has child nodes
        if (first->isText())
            s << '>';
        else {
            s << '>';

            /* -1 disables new lines. */
            if (indent != -1)
                s << Qt::endl;
        }
    } else {
        s << "/>";
    }
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4324, as _ZNK18QDomElementPrivate9afterSaveER11QTextStreamii
#if QT_CONFIG(dom)
inline void QDomElementPrivate::afterSave(QTextStream &s, int depth, int indent) const
{
    if (last) {
        QString qName(name);

        if (!prefix.isEmpty())
            qName = prefix + u':' + name;

        if (!last->isText())
            s << QString(indent < 1 ? 0 : depth * indent, u' ');

        s << "</" << qName << '>';
    }

    if (!(next && next->isText())) {
        /* -1 disables new lines. */
        if (indent != -1)
            s << Qt::endl;
    }
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1472, as _ZN15QDomNodePrivate9cloneNodeEb
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomNodePrivate::cloneNode(bool deep)
{
    QDomNodePrivate* p = new QDomNodePrivate(this, deep);
    // We are not interested in this node
    p->ref.deref();
    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1065, as _ZN15QDomNodePrivateC2EPS_b
#if QT_CONFIG(dom)
inline QDomNodePrivate::QDomNodePrivate(QDomNodePrivate *n, bool deep) : ref(1)
{
    setOwnerDocument(n->ownerDocument());
    prev = nullptr;
    next = nullptr;
    first = nullptr;
    last = nullptr;

    name = n->name;
    value = n->value;
    prefix = n->prefix;
    namespaceURI = n->namespaceURI;
    createdWithDom1Interface = n->createdWithDom1Interface;
    lineNumber = -1;
    columnNumber = -1;

    if (!deep)
        return;

    for (QDomNodePrivate* x = n->first; x; x = x->next)
        appendChild(x->cloneNode(true));
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 2694, as _ZN23QDomNamedNodeMapPrivate5cloneEP15QDomNodePrivate
#if QT_CONFIG(dom)
inline QDomNamedNodeMapPrivate* QDomNamedNodeMapPrivate::clone(QDomNodePrivate *pimpl)
{
    std::unique_ptr<QDomNamedNodeMapPrivate> m(new QDomNamedNodeMapPrivate(pimpl));
    m->readonly = readonly;
    m->appendToParent = appendToParent;

    auto it = map.constBegin();
    for (; it != map.constEnd(); ++it) {
        QDomNodePrivate *new_node = it.value()->cloneNode();
        new_node->setParent(pimpl);
        m->setNamedItem(new_node);
    }

    // we are no longer interested in ownership
    m->ref.deref();
    return m.release();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3733, as _ZN15QDomAttrPrivateC1EP19QDomDocumentPrivateP15QDomNodePrivateRK7QStringS6_
#if QT_CONFIG(dom)
inline QDomAttrPrivate::QDomAttrPrivate(QDomDocumentPrivate* d, QDomNodePrivate* p, const QString& nsURI, const QString& qName)
    : QDomNodePrivate(d, p)
{
    qt_split_namespace(prefix, name, qName, !nsURI.isNull());
    namespaceURI = nsURI;
    createdWithDom1Interface = false;
    m_specified = false;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 1044, as _ZN15QDomNodePrivate16setOwnerDocumentEP19QDomDocumentPrivate
#if QT_CONFIG(dom)
inline void QDomNodePrivate::setOwnerDocument(QDomDocumentPrivate *doc)
{
    ownerNode = doc;
    hasParent = false;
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

//  from src/xml/dom/qdom.cpp, line 3556, as _ZN24QDomCharacterDataPrivate10appendDataERK7QString
#if QT_CONFIG(dom)
inline void QDomCharacterDataPrivate::appendData(const QString& arg)
{
    value += arg;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3748, as _ZN15QDomAttrPrivate12setNodeValueERK7QString
#if QT_CONFIG(dom)
inline void QDomAttrPrivate::setNodeValue(const QString& v)
{
    value = v;
    QDomTextPrivate *t = new QDomTextPrivate(nullptr, this, v);
    // keep the refcount balanced: appendChild() does a ref anyway.
    t->ref.deref();
    if (first) {
        auto removed = removeChild(first);
        if (removed && !removed->ref.loadRelaxed()) // removeChild() already deref()ed
            delete removed;
    }
    appendChild(t);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3762, as _ZN15QDomAttrPrivate9cloneNodeEb
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomAttrPrivate::cloneNode(bool deep)
{
    QDomNodePrivate* p = new QDomAttrPrivate(this, deep);
    // We are not interested in this node
    p->ref.deref();
    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3843, as _ZNK15QDomAttrPrivate4saveER11QTextStreamii
#if QT_CONFIG(dom)
inline void QDomAttrPrivate::save(QTextStream& s, int, int) const
{
    if (namespaceURI.isNull()) {
        s << name << "=\"" << encodeText(value, true, true) << '\"';
    } else {
        s << prefix << ':' << name << "=\"" << encodeText(value, true, true) << '\"';
        /* This is a fix for 138243, as good as it gets.
         *
         * QDomElementPrivate::save() output a namespace declaration if
         * the element is in a namespace, no matter what. This function do as well, meaning
         * that we get two identical namespace declaration if we don't have the if-
         * statement below.
         *
         * This doesn't work when the parent element has the same prefix as us but
         * a different namespace. However, this can only occur by the user modifying the element,
         * and we don't do fixups by that anyway, and hence it's the user responsibility to not
         * arrive in those situations. */
        if (!ownerNode ||
           ownerNode->prefix != prefix) {
            s << " xmlns:" << prefix << "=\"" << encodeText(namespaceURI, true, true) << '\"';
        }
    }
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3742, as _ZN15QDomAttrPrivateC1EPS_b
#if QT_CONFIG(dom)
inline QDomAttrPrivate::QDomAttrPrivate(QDomAttrPrivate* n, bool deep)
    : QDomNodePrivate(n, deep)
{
    m_specified = n->specified();
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4855, as _ZN15QDomTextPrivateC1EP19QDomDocumentPrivateP15QDomNodePrivateRK7QString
#if QT_CONFIG(dom)
inline QDomTextPrivate::QDomTextPrivate(QDomDocumentPrivate* d, QDomNodePrivate* parent, const QString& val)
    : QDomCharacterDataPrivate(d, parent, val)
{
    name = u"#text"_s;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3510, as _ZN24QDomCharacterDataPrivateC2EP19QDomDocumentPrivateP15QDomNodePrivateRK7QString
#if QT_CONFIG(dom)
inline QDomCharacterDataPrivate::QDomCharacterDataPrivate(QDomDocumentPrivate* d, QDomNodePrivate* p,
                                                      const QString& data)
    : QDomNodePrivate(d, p)
{
    value = data;
    name = u"#character-data"_s;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3770, as _ZNK15QDomAttrPrivate9specifiedEv
#if QT_CONFIG(dom)
inline bool QDomAttrPrivate::specified() const
{
    return m_specified;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4866, as _ZN15QDomTextPrivate9cloneNodeEb
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomTextPrivate::cloneNode(bool deep)
{
    QDomNodePrivate* p = new QDomTextPrivate(this, deep);
    // We are not interested in this node
    p->ref.deref();
    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4893, as _ZNK15QDomTextPrivate4saveER11QTextStreamii
#if QT_CONFIG(dom)
inline void QDomTextPrivate::save(QTextStream& s, int, int) const
{
    QDomTextPrivate *that = const_cast<QDomTextPrivate*>(this);
    s << encodeText(value, !(that->parent() && that->parent()->isElement()), false, true);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4861, as _ZN15QDomTextPrivateC1EPS_b
#if QT_CONFIG(dom)
inline QDomTextPrivate::QDomTextPrivate(QDomTextPrivate* n, bool deep)
    : QDomCharacterDataPrivate(n, deep)
{
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3523, as _ZN24QDomCharacterDataPrivate9cloneNodeEb
#if QT_CONFIG(dom)
inline QDomNodePrivate* QDomCharacterDataPrivate::cloneNode(bool deep)
{
    QDomNodePrivate* p = new QDomCharacterDataPrivate(this, deep);
    // We are not interested in this node
    p->ref.deref();
    return p;
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 3518, as _ZN24QDomCharacterDataPrivateC1EPS_b
#if QT_CONFIG(dom)
inline QDomCharacterDataPrivate::QDomCharacterDataPrivate(QDomCharacterDataPrivate* n, bool deep)
    : QDomNodePrivate(n, deep)
{
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4019, as _ZN18QDomElementPrivateC1EP19QDomDocumentPrivateP15QDomNodePrivateRK7QString
#if QT_CONFIG(dom)
inline QDomElementPrivate::QDomElementPrivate(QDomDocumentPrivate* d, QDomNodePrivate* p,
                                          const QString& tagname)
    : QDomNodePrivate(d, p)
{
    name = tagname;
    m_attr = new QDomNamedNodeMapPrivate(this);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4027, as _ZN18QDomElementPrivateC1EP19QDomDocumentPrivateP15QDomNodePrivateRK7QStringS6_
#if QT_CONFIG(dom)
inline QDomElementPrivate::QDomElementPrivate(QDomDocumentPrivate* d, QDomNodePrivate* p,
        const QString& nsURI, const QString& qName)
    : QDomNodePrivate(d, p)
{
    qt_split_namespace(prefix, name, qName, !nsURI.isNull());
    namespaceURI = nsURI;
    createdWithDom1Interface = false;
    m_attr = new QDomNamedNodeMapPrivate(this);
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4077, as _ZN18QDomElementPrivate12setAttributeERK7QStringS2_
#if QT_CONFIG(dom)
inline void QDomElementPrivate::setAttribute(const QString& aname, const QString& newValue)
{
    QDomNodePrivate* n = m_attr->namedItem(aname);
    if (!n) {
        n = new QDomAttrPrivate(ownerDocument(), this, aname);
        n->setNodeValue(newValue);

        // Referencing is done by the map, so we set the reference counter back
        // to 0 here. This is ok since we created the QDomAttrPrivate.
        n->ref.deref();
        m_attr->setNamedItem(n);
    } else {
        n->setNodeValue(newValue);
    }
}
#endif  // QT_CONFIG(dom)

//  from src/xml/dom/qdom.cpp, line 4093, as _ZN18QDomElementPrivate14setAttributeNSERK7QStringS2_S2_
#if QT_CONFIG(dom)
inline void QDomElementPrivate::setAttributeNS(const QString& nsURI, const QString& qName, const QString& newValue)
{
    QString prefix, localName;
    qt_split_namespace(prefix, localName, qName, true);
    QDomNodePrivate* n = m_attr->namedItemNS(nsURI, localName);
    if (!n) {
        n = new QDomAttrPrivate(ownerDocument(), this, nsURI, qName);
        n->setNodeValue(newValue);

        // Referencing is done by the map, so we set the reference counter back
        // to 0 here. This is ok since we created the QDomAttrPrivate.
        n->ref.deref();
        m_attr->setNamedItem(n);
    } else {
        n->setNodeValue(newValue);
        n->prefix = std::move(prefix);
    }
}
#endif  // QT_CONFIG(dom)
//  -----------------------------------------------------------------------

//  A QDomElementPrivate that Python can take functions over in. Every QDomElementPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(dom)
typedef int (*CuteQDomElementPrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomElementPrivateCall1)(const void *, bool, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomElementPrivateCall2)(const void *, QTextStream *, int, int, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomElementPrivateCall3)(const void *, QTextStream *, int, int, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomElementPrivateCall4)(const void *, const QString *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomElementPrivateCall5)(const void *, QDomNodePrivate *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomElementPrivateCall6)(const void *, QDomNodePrivate *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomElementPrivateCall7)(const void *, QDomNodePrivate *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomElementPrivateCall8)(const void *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void * (*CuteQDomElementPrivateCall9)(const void *, QDomNodePrivate *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomElementPrivateCall10)(const void *, int *);
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
typedef void (*CuteQDomElementPrivateCall11)(const void *, int *);
#endif  // QT_CONFIG(dom)
class CuteQDomElementPrivate : public QDomElementPrivate {
public:
  using QDomElementPrivate::QDomElementPrivate;
  CuteQDomElementPrivate(const QDomElementPrivate & other) : QDomElementPrivate(other) {}
  void *taken[12] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZNK15QDomNodePrivate8nodeTypeEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate9cloneNodeEb")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZNK15QDomNodePrivate4saveER11QTextStreamii")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZNK15QDomNodePrivate9afterSaveER11QTextStreamii")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate12setNodeValueERK7QString")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate12insertBeforeEPS_S0_")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate11insertAfterEPS_S0_")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate12replaceChildEPS_S0_")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate11removeChildEPS_")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate11appendChildEPS_")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate9normalizeEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
#if QT_CONFIG(dom)
    if (!std::strcmp(key, "_ZN15QDomNodePrivate5clearEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(dom)
    return false;
  }

#if QT_CONFIG(dom)
  //  QDomNode::NodeType QDomElementPrivate::nodeType() const
  QDomNode::NodeType nodeType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQDomElementPrivateCall0 call = reinterpret_cast<CuteQDomElementPrivateCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QDomNode::NodeType>(given);
    }
    return QDomElementPrivate::nodeType();
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomElementPrivate::cloneNode(bool deep)
  QDomNodePrivate *cloneNode(bool deep) override {
    if (taken[1]) {
      int handled = 0;
      CuteQDomElementPrivateCall1 call = reinterpret_cast<CuteQDomElementPrivateCall1>(taken[1]);
      void * given = call(this, deep, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomElementPrivate::cloneNode(deep);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomElementPrivate::save(QTextStream &s, int a1, int a2) const
  void save(QTextStream &s, int a1, int a2) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQDomElementPrivateCall2 call = reinterpret_cast<CuteQDomElementPrivateCall2>(taken[2]);
      call(this, &s, a1, a2, &handled);
      if (handled) return;
    }
    QDomElementPrivate::save(s, a1, a2);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomElementPrivate::afterSave(QTextStream &s, int a1, int a2)
  //      const
  void afterSave(QTextStream &s, int a1, int a2) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQDomElementPrivateCall3 call = reinterpret_cast<CuteQDomElementPrivateCall3>(taken[3]);
      call(this, &s, a1, a2, &handled);
      if (handled) return;
    }
    QDomElementPrivate::afterSave(s, a1, a2);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomNodePrivate::setNodeValue(const QString &v)
  void setNodeValue(const QString &v) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDomElementPrivateCall4 call = reinterpret_cast<CuteQDomElementPrivateCall4>(taken[4]);
      call(this, &v, &handled);
      if (handled) return;
    }
    QDomNodePrivate::setNodeValue(v);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomNodePrivate::insertBefore(QDomNodePrivate
  //      *newChild, QDomNodePrivate *refChild)
  QDomNodePrivate *insertBefore(
      QDomNodePrivate *newChild,
      QDomNodePrivate *refChild) override {
    if (taken[5]) {
      int handled = 0;
      CuteQDomElementPrivateCall5 call = reinterpret_cast<CuteQDomElementPrivateCall5>(taken[5]);
      void * given = call(this, newChild, refChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomNodePrivate::insertBefore(newChild, refChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomNodePrivate::insertAfter(QDomNodePrivate
  //      *newChild, QDomNodePrivate *refChild)
  QDomNodePrivate *insertAfter(
      QDomNodePrivate *newChild,
      QDomNodePrivate *refChild) override {
    if (taken[6]) {
      int handled = 0;
      CuteQDomElementPrivateCall6 call = reinterpret_cast<CuteQDomElementPrivateCall6>(taken[6]);
      void * given = call(this, newChild, refChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomNodePrivate::insertAfter(newChild, refChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomNodePrivate::replaceChild(QDomNodePrivate
  //      *newChild, QDomNodePrivate *oldChild)
  QDomNodePrivate *replaceChild(
      QDomNodePrivate *newChild,
      QDomNodePrivate *oldChild) override {
    if (taken[7]) {
      int handled = 0;
      CuteQDomElementPrivateCall7 call = reinterpret_cast<CuteQDomElementPrivateCall7>(taken[7]);
      void * given = call(this, newChild, oldChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomNodePrivate::replaceChild(newChild, oldChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomNodePrivate::removeChild(QDomNodePrivate
  //      *oldChild)
  QDomNodePrivate *removeChild(QDomNodePrivate *oldChild) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDomElementPrivateCall8 call = reinterpret_cast<CuteQDomElementPrivateCall8>(taken[8]);
      void * given = call(this, oldChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomNodePrivate::removeChild(oldChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  QDomNodePrivate *QDomNodePrivate::appendChild(QDomNodePrivate
  //      *newChild)
  QDomNodePrivate *appendChild(QDomNodePrivate *newChild) override {
    if (taken[9]) {
      int handled = 0;
      CuteQDomElementPrivateCall9 call = reinterpret_cast<CuteQDomElementPrivateCall9>(taken[9]);
      void * given = call(this, newChild, &handled);
      if (handled) return static_cast<QDomNodePrivate *>(given);
    }
    return QDomNodePrivate::appendChild(newChild);
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomNodePrivate::normalize()
  void normalize() override {
    if (taken[10]) {
      int handled = 0;
      CuteQDomElementPrivateCall10 call = reinterpret_cast<CuteQDomElementPrivateCall10>(taken[10]);
      call(this, &handled);
      if (handled) return;
    }
    QDomNodePrivate::normalize();
  }
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
  //  void QDomNodePrivate::clear()
  void clear() override {
    if (taken[11]) {
      int handled = 0;
      CuteQDomElementPrivateCall11 call = reinterpret_cast<CuteQDomElementPrivateCall11>(taken[11]);
      call(this, &handled);
      if (handled) return;
    }
    QDomNodePrivate::clear();
  }
#endif  // QT_CONFIG(dom)
};

//  QDomElementPrivate::~QDomElementPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDomElementPrivateD1Ev(QDomElementPrivate *self) {
  delete self;
}

#if QT_CONFIG(dom)
//  QString QDomElementPrivate::attribute(const QString &name, const QString
//      &defValue) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QDomElementPrivate9attributeERK7QStringS2_(
    const QDomElementPrivate *self,
    const QString *name,
    const QString *defValue) {
  return new QString(self->attribute(*name, *defValue));
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QString QDomElementPrivate::attributeNS(const QString &nsURI, const
//      QString &localName, const QString &defValue) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QDomElementPrivate11attributeNSERK7QStringS2_S2_(
    const QDomElementPrivate *self,
    const QString *nsURI,
    const QString *localName,
    const QString *defValue) {
  return new QString(self->attributeNS(*nsURI, *localName, *defValue));
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  void QDomElementPrivate::removeAttribute(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDomElementPrivate15removeAttributeERK7QString(
    QDomElementPrivate *self,
    const QString *name) {
  self->removeAttribute(*name);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomAttrPrivate *QDomElementPrivate::attributeNode(const QString &name)
extern "C" Q_DECL_EXPORT
QDomAttrPrivate *ritual_ZN18QDomElementPrivate13attributeNodeERK7QString(
    QDomElementPrivate *self,
    const QString *name) {
  return self->attributeNode(*name);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomAttrPrivate *QDomElementPrivate::attributeNodeNS(const QString
//      &nsURI, const QString &localName)
extern "C" Q_DECL_EXPORT
QDomAttrPrivate *ritual_ZN18QDomElementPrivate15attributeNodeNSERK7QStringS2_(
    QDomElementPrivate *self,
    const QString *nsURI,
    const QString *localName) {
  return self->attributeNodeNS(*nsURI, *localName);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomAttrPrivate *QDomElementPrivate::setAttributeNode(QDomAttrPrivate
//      *newAttr)
extern "C" Q_DECL_EXPORT
QDomAttrPrivate *ritual_ZN18QDomElementPrivate16setAttributeNodeEP15QDomAttrPrivate(
    QDomElementPrivate *self,
    QDomAttrPrivate *newAttr) {
  return self->setAttributeNode(newAttr);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomAttrPrivate *QDomElementPrivate::setAttributeNodeNS(QDomAttrPrivate
//      *newAttr)
extern "C" Q_DECL_EXPORT
QDomAttrPrivate *ritual_ZN18QDomElementPrivate18setAttributeNodeNSEP15QDomAttrPrivate(
    QDomElementPrivate *self,
    QDomAttrPrivate *newAttr) {
  return self->setAttributeNodeNS(newAttr);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomAttrPrivate *QDomElementPrivate::removeAttributeNode(QDomAttrPrivate
//      *oldAttr)
extern "C" Q_DECL_EXPORT
QDomAttrPrivate *ritual_ZN18QDomElementPrivate19removeAttributeNodeEP15QDomAttrPrivate(
    QDomElementPrivate *self,
    QDomAttrPrivate *oldAttr) {
  return self->removeAttributeNode(oldAttr);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  bool QDomElementPrivate::hasAttribute(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDomElementPrivate12hasAttributeERK7QString(
    const QDomElementPrivate *self,
    const QString *name) {
  return self->hasAttribute(*name);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  bool QDomElementPrivate::hasAttributeNS(const QString &nsURI, const
//      QString &localName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDomElementPrivate14hasAttributeNSERK7QStringS2_(
    const QDomElementPrivate *self,
    const QString *nsURI,
    const QString *localName) {
  return self->hasAttributeNS(*nsURI, *localName);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QString QDomElementPrivate::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QDomElementPrivate4textEv(
    const QDomElementPrivate *self) {
  return new QString(self->text());
}
#endif  // QT_CONFIG(dom)

//  QDomNamedNodeMapPrivate *QDomElementPrivate::attributes()
extern "C" Q_DECL_EXPORT
QDomNamedNodeMapPrivate *ritual_ZN18QDomElementPrivate10attributesEv(
    QDomElementPrivate *self) {
  return self->attributes();
}

#if QT_CONFIG(dom)
//  bool QDomElementPrivate::hasAttributes() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDomElementPrivate13hasAttributesEv(
    const QDomElementPrivate *self) {
  return self->hasAttributes();
}
#endif  // QT_CONFIG(dom)

//  QDomNode::NodeType QDomElementPrivate::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_ZNK18QDomElementPrivate8nodeTypeEv(
    const QDomElementPrivate *self) {
  return self->nodeType();
}

//  QDomNodePrivate *QDomElementPrivate::cloneNode(bool deep)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_ZN18QDomElementPrivate9cloneNodeEb(
    QDomElementPrivate *self,
    bool deep) {
  return self->cloneNode(deep);
}

//  void QDomElementPrivate::save(QTextStream &s, int a1, int a2) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QDomElementPrivate4saveER11QTextStreamii(
    const QDomElementPrivate *self,
    QTextStream *s,
    int a1,
    int a2) {
  self->save(*s, a1, a2);
}

//  void QDomElementPrivate::afterSave(QTextStream &s, int a1, int a2) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QDomElementPrivate9afterSaveER11QTextStreamii(
    const QDomElementPrivate *self,
    QTextStream *s,
    int a1,
    int a2) {
  self->afterSave(*s, a1, a2);
}

//  a Python function taken by a CuteQDomElementPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDomElementPrivate(
    QDomElementPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDomElementPrivate *>(self)->take(key, call);
}

//  QDomNode::NodeType QDomElementPrivate::nodeType() const
extern "C" Q_DECL_EXPORT
QDomNode::NodeType ritual_own_ZNK18QDomElementPrivate8nodeTypeEv(
    const QDomElementPrivate *self) {
  return self->QDomElementPrivate::nodeType();
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  reads the data member QDomNamedNodeMapPrivate *
//      QDomElementPrivate::m_attr
extern "C" Q_DECL_EXPORT
QDomNamedNodeMapPrivate *ritual_get_18QDomElementPrivate6m_attr(
    QDomElementPrivate *self) {
  return self->m_attr;
}

//  writes the data member QDomNamedNodeMapPrivate *
//      QDomElementPrivate::m_attr
extern "C" Q_DECL_EXPORT
void ritual_set_18QDomElementPrivate6m_attr(
    QDomElementPrivate *self,
    QDomNamedNodeMapPrivate *value) {
  self->m_attr = value;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomElementPrivate::QDomElementPrivate(QDomDocumentPrivate *a0,
//      QDomNodePrivate *parent, const QString &name)
extern "C" Q_DECL_EXPORT
QDomElementPrivate *ritual_ZN18QDomElementPrivateC1EP19QDomDocumentPrivateP15QDomNodePrivateRK7QString(
    QDomDocumentPrivate *a0,
    QDomNodePrivate *parent,
    const QString *name) {
  return new CuteQDomElementPrivate(a0, parent, *name);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomElementPrivate::QDomElementPrivate(QDomDocumentPrivate *a0,
//      QDomNodePrivate *parent, const QString &nsURI, const QString &qName)
extern "C" Q_DECL_EXPORT
QDomElementPrivate *ritual_ZN18QDomElementPrivateC1EP19QDomDocumentPrivateP15QDomNodePrivateRK7QStringS6_(
    QDomDocumentPrivate *a0,
    QDomNodePrivate *parent,
    const QString *nsURI,
    const QString *qName) {
  return new CuteQDomElementPrivate(a0, parent, *nsURI, *qName);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomElementPrivate::QDomElementPrivate(QDomElementPrivate *n, bool deep)
extern "C" Q_DECL_EXPORT
QDomElementPrivate *ritual_ZN18QDomElementPrivateC1EPS_b(
    QDomElementPrivate *n,
    bool deep) {
  return new CuteQDomElementPrivate(n, deep);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomElementPrivate::QDomElementPrivate(const QDomElementPrivate &other)
extern "C" Q_DECL_EXPORT
QDomElementPrivate *ritual_ZN18QDomElementPrivateC1ERKS_(
    const QDomElementPrivate *other) {
  return new CuteQDomElementPrivate(*other);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  QDomNodePrivate *QDomElementPrivate::cloneNode(bool deep)
extern "C" Q_DECL_EXPORT
QDomNodePrivate *ritual_own_ZN18QDomElementPrivate9cloneNodeEb(
    QDomElementPrivate *self,
    bool deep) {
  return self->QDomElementPrivate::cloneNode(deep);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  void QDomElementPrivate::save(QTextStream &s, int a1, int a2) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18QDomElementPrivate4saveER11QTextStreamii(
    const QDomElementPrivate *self,
    QTextStream *s,
    int a1,
    int a2) {
  self->QDomElementPrivate::save(*s, a1, a2);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  void QDomElementPrivate::afterSave(QTextStream &s, int a1, int a2) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18QDomElementPrivate9afterSaveER11QTextStreamii(
    const QDomElementPrivate *self,
    QTextStream *s,
    int a1,
    int a2) {
  self->QDomElementPrivate::afterSave(*s, a1, a2);
}
#endif  // QT_CONFIG(dom)

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  void QDomElementPrivate::setAttribute(const QString &name, const QString
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDomElementPrivate12setAttributeERK7QStringS2_(
    QDomElementPrivate *self,
    const QString *name,
    const QString *value) {
  self->setAttribute(*name, *value);
}
#endif  // QT_CONFIG(dom)

#if QT_CONFIG(dom)
//  void QDomElementPrivate::setAttributeNS(const QString &nsURI, const
//      QString &qName, const QString &newValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDomElementPrivate14setAttributeNSERK7QStringS2_S2_(
    QDomElementPrivate *self,
    const QString *nsURI,
    const QString *qName,
    const QString *newValue) {
  self->setAttributeNS(*nsURI, *qName, *newValue);
}
#endif  // QT_CONFIG(dom)

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  the QMetaType of QDomElementPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomElementPrivate() {
  return new QMetaType(QMetaType::fromType<QDomElementPrivate>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
